import sys
from pathlib import Path

_PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(_PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(_PROJECT_ROOT))

import logging

from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient

from src.qdrant_factory import get_client, COLLECTION_NAME

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)

MODEL_NAME = "all-MiniLM-L6-v2"
TOP_K = 5

_EMBEDDING_MODEL: SentenceTransformer | None = None


def get_embedding_model() -> SentenceTransformer:
    global _EMBEDDING_MODEL
    if _EMBEDDING_MODEL is None:
        logger.info("Loading embedding model: %s", MODEL_NAME)
        _EMBEDDING_MODEL = SentenceTransformer(MODEL_NAME)
    return _EMBEDDING_MODEL


def retrieve(
    question: str,
    client: QdrantClient | None = None,
    top_k: int = TOP_K,
) -> list[dict]:
    if client is None:
        client = get_client()

    model = get_embedding_model()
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

    return output


def main() -> None:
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
