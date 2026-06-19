import sys
from pathlib import Path

_PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(_PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(_PROJECT_ROOT))

import logging
import os
from uuid import UUID

from qdrant_client import QdrantClient
from qdrant_client.http.models import Distance, PointStruct, VectorParams

logger = logging.getLogger(__name__)

EMBEDDINGS_PATH = _PROJECT_ROOT / "data" / "curated" / "embeddings.parquet"

COLLECTION_NAME = os.environ.get("QDRANT_COLLECTION", "rag_forge")
DIMENSION = 384


def _load_embeddings() -> list[dict]:
    from pyspark.sql import SparkSession

    spark = (
        SparkSession.builder.appName("RAGForge-QdrantFactory")
        .master("local[*]")
        .getOrCreate()
    )
    df = spark.read.parquet(str(EMBEDDINGS_PATH))
    rows = df.collect()
    spark.stop()
    logger.info("Loaded %d embeddings from %s", len(rows), EMBEDDINGS_PATH)
    return rows


def _build_points(rows: list[dict]) -> list[PointStruct]:
    points = []
    for r in rows:
        chunk_id_str = r["chunk_id"]
        try:
            point_id = UUID(chunk_id_str)
        except ValueError:
            point_id = chunk_id_str
        points.append(
            PointStruct(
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
            )
        )
    return points


def _ensure_collection(client: QdrantClient) -> None:
    if not client.collection_exists(COLLECTION_NAME):
        logger.info("Collection '%s' not found. Creating and populating …", COLLECTION_NAME)
        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(size=DIMENSION, distance=Distance.COSINE),
        )
        rows = _load_embeddings()
        points = _build_points(rows)
        client.upsert(collection_name=COLLECTION_NAME, points=points)
        info = client.get_collection(COLLECTION_NAME)
        logger.info(
            "Collection '%s' ready — %d points", COLLECTION_NAME, info.points_count
        )
    else:
        info = client.get_collection(COLLECTION_NAME)
        logger.info(
            "Collection '%s' exists — %d points", COLLECTION_NAME, info.points_count
        )


def get_client() -> QdrantClient:
    mode = os.environ.get("QDRANT_MODE", "memory")

    if mode == "docker":
        host = os.environ.get("QDRANT_HOST", "localhost")
        port = int(os.environ.get("QDRANT_PORT", "6333"))
        logger.info("Connecting to Qdrant at %s:%s", host, port)
        client = QdrantClient(host=host, port=port)
    else:
        logger.info("Using in-memory Qdrant")
        client = QdrantClient(":memory:")

    _ensure_collection(client)
    return client
