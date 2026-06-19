import logging
from pathlib import Path
from uuid import UUID

from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)

EMBEDDINGS_PATH = (
    Path(__file__).resolve().parents[1] / "data" / "curated" / "embeddings.parquet"
)

COLLECTION_NAME = "rag_forge"
MODEL_NAME = "all-MiniLM-L6-v2"
TOP_K = 5


def _build_client() -> QdrantClient:
    from pyspark.sql import SparkSession
    from pyspark.sql.types import ArrayType, FloatType

    spark = SparkSession.builder \
        .appName("RAGForge-Retrieve-Temp") \
        .master("local[*]") \
        .getOrCreate()

    if not EMBEDDINGS_PATH.exists():
        raise FileNotFoundError(f"Embeddings not found at {EMBEDDINGS_PATH}")

    df = spark.read.parquet(str(EMBEDDINGS_PATH))
    client = QdrantClient(":memory:")

    from qdrant_client.http.models import Distance, VectorParams, PointStruct

    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=VectorParams(size=384, distance=Distance.COSINE),
    )

    rows = df.collect()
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

    client.upsert(collection_name=COLLECTION_NAME, points=points)
    spark.stop()
    return client


def retrieve(
    question: str,
    client: QdrantClient | None = None,
    top_k: int = TOP_K,
) -> list[dict]:
    close_client = False
    if client is None:
        logger.info("Building in-memory Qdrant from embeddings.parquet …")
        client = _build_client()
        close_client = True

    logger.info("Loading model: %s", MODEL_NAME)
    model = SentenceTransformer(MODEL_NAME)
    embedding = model.encode(question, normalize_embeddings=True).tolist()

    logger.info("Searching top-%d in collection '%s' …", top_k, COLLECTION_NAME)
    response = client.query_points(
        collection_name=COLLECTION_NAME,
        query=embedding,
        limit=top_k,
        with_payload=True,
        with_vectors=False,
    )

    output = []
    for i, scored in enumerate(response.points):
        output.append({
            "rank": i + 1,
            "score": round(scored.score, 4),
            "document_id": scored.payload.get("document_id", ""),
            "chunk_index": scored.payload.get("chunk_index", ""),
            "category": scored.payload.get("category", ""),
            "file_type": scored.payload.get("file_type", ""),
            "source_file_name": scored.payload.get("source_file_name", ""),
            "chunk_text": scored.payload.get("chunk_text", ""),
        })

    if close_client:
        client.close()

    return output


def main() -> None:
    import sys

    if len(sys.argv) < 2:
        question = input("Enter your question: ")
    else:
        question = " ".join(sys.argv[1:])

    if not question.strip():
        print("No question provided.")
        return

    results = retrieve(question)

    print(f"\n{'=' * 60}")
    print(f"Question: {question}")
    print(f"Top {len(results)} results")
    print(f"{'=' * 60}")

    for r in results:
        print(f"\n--- Result #{r['rank']} (score: {r['score']}) ---")
        print(f"  Document: {r['document_id']}")
        print(f"  Category: {r['category']}  |  Type: {r['file_type']}")
        print(f"  Source:   {r['source_file_name']}")
        chunk_preview = r['chunk_text'][:200].replace("\n", " ")
        print(f"  Text: {chunk_preview}...")


if __name__ == "__main__":
    main()
