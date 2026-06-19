import logging
import sys
from pathlib import Path
from uuid import UUID

from qdrant_client import QdrantClient
from qdrant_client.http.models import (
    Distance,
    PointStruct,
    VectorParams,
)
from pyspark.sql import SparkSession

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)

EMBEDDINGS_PATH = (
    Path(__file__).resolve().parents[1] / "data" / "curated" / "embeddings.parquet"
)

COLLECTION_NAME = "rag_forge"
DIMENSION = 384


def main() -> None:
    if not EMBEDDINGS_PATH.exists():
        logger.error("Embeddings parquet not found at %s", EMBEDDINGS_PATH)
        return

    spark = SparkSession.builder \
        .appName("RAGForge-IndexQdrant") \
        .master("local[*]") \
        .getOrCreate()

    logger.info("Reading embeddings from %s", EMBEDDINGS_PATH)
    df = spark.read.parquet(str(EMBEDDINGS_PATH))
    rows = df.collect()
    logger.info("Loaded %d embeddings.", len(rows))

    client = QdrantClient(":memory:")
    logger.info("Connected to in-memory Qdrant.")

    if client.collection_exists(COLLECTION_NAME):
        client.delete_collection(COLLECTION_NAME)
        logger.info("Deleted existing collection: %s", COLLECTION_NAME)

    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=VectorParams(size=DIMENSION, distance=Distance.COSINE),
    )
    logger.info(
        "Created collection '%s' (size=%d, distance=COSINE).",
        COLLECTION_NAME, DIMENSION,
    )

    points = []
    for r in rows:
        chunk_id_str = r["chunk_id"]
        try:
            point_id = UUID(chunk_id_str)
        except ValueError:
            point_id = chunk_id_str

        points.append(PointStruct(
            id=point_id,
            vector=r["embedding"],
            payload={
                "document_id": r["document_id"],
                "category": r["category"],
                "file_type": r["file_type"],
                "chunk_index": r["chunk_index"],
                "source_file_name": r["source_file_name"],
                "chunk_text": r["chunk_text"],
            },
        ))

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points,
    )
    logger.info("Upserted %d points.", len(points))

    collection_info = client.get_collection(COLLECTION_NAME)
    print(f"\nCollection: {COLLECTION_NAME}")
    print(f"Points:     {collection_info.points_count}")
    print(f"Dimension:  {collection_info.config.params.vectors.size}")
    print(f"Distance:   {collection_info.config.params.vectors.distance}")

    client.close()
    spark.stop()


if __name__ == "__main__":
    main()
