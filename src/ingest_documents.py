import logging
import sys
from pathlib import Path

from pyspark.sql import SparkSession
from pyspark.sql.types import StringType, IntegerType, MapType, StructType, StructField

sys.path.insert(0, str(Path(__file__).parent))
from document_parsers import parse_document, PARSER_MAP

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)

RAW_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"
OUTPUT_DIR = Path(__file__).resolve().parents[1] / "data" / "processed" / "documents.parquet"

SCHEMA = StructType([
    StructField("document_id", StringType(), nullable=False),
    StructField("file_name", StringType(), nullable=False),
    StructField("file_path", StringType(), nullable=False),
    StructField("file_type", StringType(), nullable=False),
    StructField("category", StringType(), nullable=True),
    StructField("version", StringType(), nullable=True),
    StructField("raw_text", StringType(), nullable=True),
    StructField("word_count", IntegerType(), nullable=True),
    StructField("metadata", MapType(StringType(), StringType()), nullable=True),
])


def collect_file_paths(root: Path) -> list[Path]:
    supported_exts = set(PARSER_MAP.keys())
    files: list[Path] = []
    for p in root.rglob("*"):
        if p.is_file() and p.suffix.lower() in supported_exts:
            files.append(p)
    return sorted(files)


def main() -> None:
    logger.info("Scanning %s for documents …", RAW_DIR)
    file_paths = collect_file_paths(RAW_DIR)
    logger.info("Found %d supported files.", len(file_paths))

    processed = 0
    skipped = 0
    failed = 0
    rows: list[dict] = []

    for path in file_paths:
        try:
            result = parse_document(str(path))
        except Exception as e:
            logger.warning("Failed to parse %s: %s", path.name, e)
            failed += 1
            continue
        if result is None:
            skipped += 1
            continue
        metadata = {k: str(v) for k, v in result["metadata"].items()}
        rows.append({
            "document_id": result["document_id"],
            "file_name": result["file_name"],
            "file_path": result["file_path"],
            "file_type": result["file_type"],
            "category": result["category"],
            "version": result["version"],
            "raw_text": result["raw_text"],
            "word_count": result["word_count"],
            "metadata": metadata,
        })
        processed += 1

    logger.info(
        "Parsed %d of %d files (%d skipped).",
        processed, len(file_paths), skipped,
    )

    if not rows:
        logger.warning("No documents to write. Exiting.")
        return

    spark = SparkSession.builder \
        .appName("RAGForge-Ingestion") \
        .master("local[*]") \
        .config("spark.sql.adaptive.enabled", "true") \
        .getOrCreate()

    df = spark.createDataFrame(rows, schema=SCHEMA)

    df.coalesce(1).write.mode("overwrite").parquet(str(OUTPUT_DIR))
    logger.info("Wrote %d rows to %s", df.count(), OUTPUT_DIR)

    print(f"\nProcessed: {processed}")
    print(f"Skipped:   {skipped}")
    print(f"Failed:    {failed}")

    spark.stop()


if __name__ == "__main__":
    main()
