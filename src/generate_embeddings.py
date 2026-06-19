import logging
import sys
from pathlib import Path

from sentence_transformers import SentenceTransformer
from pyspark.sql import SparkSession
from pyspark.sql.types import (
    ArrayType,
    FloatType,
    IntegerType,
    StringType,
    StructField,
    StructType,
)
from tqdm import tqdm

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)

CHUNKS_PATH = (
    Path(__file__).resolve().parents[1] / "data" / "processed" / "chunks.parquet"
)
OUTPUT_DIR = (
    Path(__file__).resolve().parents[1] / "data" / "curated" / "embeddings.parquet"
)

MODEL_NAME = "all-MiniLM-L6-v2"
BATCH_SIZE = 32
EMBEDDING_DIMENSION = 384

OUTPUT_SCHEMA = StructType([
    StructField("chunk_id", StringType(), nullable=False),
    StructField("document_id", StringType(), nullable=False),
    StructField("chunk_index", IntegerType(), nullable=False),
    StructField("chunk_text", StringType(), nullable=False),
    StructField("chunk_word_count", IntegerType(), nullable=False),
    StructField("category", StringType(), nullable=True),
    StructField("file_type", StringType(), nullable=True),
    StructField("source_file_name", StringType(), nullable=True),
    StructField("embedding_model", StringType(), nullable=False),
    StructField("embedding_dimension", IntegerType(), nullable=False),
    StructField("embedding", ArrayType(FloatType()), nullable=False),
])


def main() -> None:
    if not CHUNKS_PATH.exists():
        logger.error("Chunks parquet not found at %s", CHUNKS_PATH)
        return

    logger.info("Loading model: %s", MODEL_NAME)
    model = SentenceTransformer(MODEL_NAME)
    logger.info("Model loaded. Max sequence length: %d", model.max_seq_length)

    spark = SparkSession.builder \
        .appName("RAGForge-Embeddings") \
        .master("local[*]") \
        .getOrCreate()

    logger.info("Reading chunks from %s", CHUNKS_PATH)
    df = spark.read.parquet(str(CHUNKS_PATH))
    rows = df.collect()
    logger.info("Loaded %d chunks.", len(rows))

    texts = [r["chunk_text"] for r in rows]

    logger.info(
        "Generating embeddings (batch_size=%d) …", BATCH_SIZE
    )
    embeddings = model.encode(
        texts,
        batch_size=BATCH_SIZE,
        show_progress_bar=True,
        normalize_embeddings=True,
    )
    logger.info("Generated %d embeddings, dimension=%d", len(embeddings), EMBEDDING_DIMENSION)

    output_rows = []
    for r, emb in tqdm(
        zip(rows, embeddings), total=len(rows), desc="Building rows"
    ):
        output_rows.append({
            "chunk_id": r["chunk_id"],
            "document_id": r["document_id"],
            "chunk_index": r["chunk_index"],
            "chunk_text": r["chunk_text"],
            "chunk_word_count": r["chunk_word_count"],
            "category": r["category"],
            "file_type": r["file_type"],
            "source_file_name": r["source_file_name"],
            "embedding_model": MODEL_NAME,
            "embedding_dimension": EMBEDDING_DIMENSION,
            "embedding": emb.tolist(),
        })

    out_df = spark.createDataFrame(output_rows, schema=OUTPUT_SCHEMA)
    out_df.coalesce(1).write.mode("overwrite").parquet(str(OUTPUT_DIR))

    count = out_df.count()
    logger.info("Wrote %d rows to %s", count, OUTPUT_DIR)
    print(f"\nEmbeddings generated: {count}")
    print(f"Model: {MODEL_NAME}")
    print(f"Dimension: {EMBEDDING_DIMENSION}")
    print(f"Output: {OUTPUT_DIR}")

    spark.stop()


if __name__ == "__main__":
    main()
