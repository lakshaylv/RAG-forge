import logging
import uuid
import sys
from pathlib import Path

from pyspark.sql import SparkSession, Row
from pyspark.sql.types import StructType, StructField, StringType, IntegerType

sys.path.insert(0, str(Path(__file__).parent))
from document_parsers import CATEGORY_MAP

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)

DOCUMENTS_PATH = (
    Path(__file__).resolve().parents[1] / "data" / "processed" / "documents.parquet"
)
OUTPUT_DIR = (
    Path(__file__).resolve().parents[1] / "data" / "processed" / "chunks.parquet"
)

MAX_WORDS = 250
OVERLAP = 50

CHUNK_SCHEMA = StructType([
    StructField("chunk_id", StringType(), nullable=False),
    StructField("document_id", StringType(), nullable=False),
    StructField("chunk_index", IntegerType(), nullable=False),
    StructField("chunk_text", StringType(), nullable=False),
    StructField("chunk_word_count", IntegerType(), nullable=False),
    StructField("category", StringType(), nullable=True),
    StructField("file_type", StringType(), nullable=True),
    StructField("source_file_name", StringType(), nullable=True),
])


def chunk_text(raw_text: str, max_words: int, overlap: int) -> list[list[str]]:
    paragraphs = [p.strip() for p in raw_text.split("\n\n") if p.strip()]
    chunks: list[list[str]] = []
    carry: list[str] = []

    for para in paragraphs:
        p_words = para.split()
        if not p_words:
            continue

        combined = carry + p_words

        if len(combined) <= max_words:
            carry = combined
            continue

        if carry:
            chunks.append(carry)
            carry = carry[-overlap:] if len(carry) >= overlap else carry[:]

        while len(p_words) > max_words:
            chunk = p_words[:max_words]
            chunks.append(chunk)
            p_words = p_words[max_words - overlap:]

        carry = p_words

    if carry:
        chunks.append(carry)

    return chunks


def _build_row(
    doc_id: str,
    chunk_words: list[str],
    chunk_index: int,
    category: str,
    file_type: str,
    source_file_name: str,
) -> Row:
    return Row(
        chunk_id=str(uuid.uuid4()),
        document_id=doc_id,
        chunk_index=chunk_index,
        chunk_text=" ".join(chunk_words),
        chunk_word_count=len(chunk_words),
        category=category,
        file_type=file_type,
        source_file_name=source_file_name,
    )


def process_document(row: Row) -> list[Row]:
    raw_text = row["raw_text"]
    if not raw_text or not raw_text.strip():
        logger.warning("Skipping empty document: %s", row["document_id"])
        return []

    word_chunks = chunk_text(raw_text, MAX_WORDS, OVERLAP)
    out = []
    for i, wc in enumerate(word_chunks):
        out.append(_build_row(
            doc_id=row["document_id"],
            chunk_words=wc,
            chunk_index=i,
            category=row["category"],
            file_type=row["file_type"],
            source_file_name=row["file_name"],
        ))
    return out


def main() -> None:
    if not DOCUMENTS_PATH.exists():
        logger.error("Documents parquet not found at %s", DOCUMENTS_PATH)
        return

    spark = SparkSession.builder \
        .appName("RAGForge-Chunking") \
        .master("local[*]") \
        .config("spark.sql.adaptive.enabled", "true") \
        .getOrCreate()

    logger.info("Reading documents from %s", DOCUMENTS_PATH)
    df = spark.read.parquet(str(DOCUMENTS_PATH))
    doc_count = df.count()
    logger.info("Loaded %d documents.", doc_count)

    chunk_rows = df.rdd.flatMap(process_document)
    chunk_df = spark.createDataFrame(chunk_rows, schema=CHUNK_SCHEMA)

    chunk_df.coalesce(1).write.mode("overwrite").parquet(str(OUTPUT_DIR))

    total_chunks = chunk_df.count()
    print(f"\nDocuments processed: {doc_count}")
    print(f"Total chunks created: {total_chunks}")
    print(f"Avg chunks per doc: {total_chunks / doc_count:.1f}")
    print(f"Output: {OUTPUT_DIR}")

    spark.stop()


if __name__ == "__main__":
    main()
