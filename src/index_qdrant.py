import sys
from pathlib import Path

_PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(_PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(_PROJECT_ROOT))

import logging

from pyspark.sql import SparkSession

from src.qdrant_factory import (
    EMBEDDINGS_PATH,
    COLLECTION_NAME,
    get_client,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)


def main() -> None:
    if not EMBEDDINGS_PATH.exists():
        logger.error("Embeddings parquet not found at %s", EMBEDDINGS_PATH)
        return

    spark = (
        SparkSession.builder.appName("RAGForge-IndexQdrant")
        .master("local[*]")
        .getOrCreate()
    )

    logger.info("Reading embeddings from %s", EMBEDDINGS_PATH)
    df = spark.read.parquet(str(EMBEDDINGS_PATH))
    rows = df.collect()
    logger.info("Loaded %d embeddings.", len(rows))

    client = get_client()
    info = client.get_collection(COLLECTION_NAME)
    print(f"\nCollection: {COLLECTION_NAME}")
    print(f"Points:     {info.points_count}")
    print(f"Dimension:  {info.config.params.vectors.size}")
    print(f"Distance:   {info.config.params.vectors.distance}")

    client.close()
    spark.stop()


if __name__ == "__main__":
    main()
