import sys
from pathlib import Path

# Ensure project root is on sys.path for both `python src/xxx.py` and `uvicorn api.main:app`
_PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(_PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(_PROJECT_ROOT))

import logging
import os

from openai import OpenAI

from src.retrieve_chunks import retrieve

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """You are a helpful technical assistant for NexusCore Technologies.
Answer the user's question using only the context provided below.
If the context does not contain enough information to answer, say so clearly.
Cite the source document names where relevant."""


def answer_question(
    question: str,
    history: list[dict] | None = None,
    top_k: int = 5,
) -> dict:
    client = OpenAI(
        api_key=os.environ["OPENROUTER_API_KEY"],
        base_url=os.environ.get("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1"),
    )
    model = os.environ.get("OPENROUTER_MODEL", "deepseek/deepseek-v4-flash")

    chunks = retrieve(question, top_k=top_k)

    context_parts = []
    sources = []
    for c in chunks:
        context_parts.append(
            f"[Source: {c['source_file_name']}]\n{c['chunk_text']}"
        )
        sources.append({
            "document_id": c["document_id"],
            "score": c["score"],
            "source_file_name": c["source_file_name"],
            "category": c["category"],
        })
    context = "\n\n".join(context_parts)

    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    if history:
        messages.extend(history)
    messages.append({
        "role": "user",
        "content": f"Context:\n{context}\n\nQuestion: {question}",
    })

    logger.info("Sending to %s via OpenRouter …", model)
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0.3,
        max_tokens=1024,
    )

    answer = response.choices[0].message.content

    return {
        "question": question,
        "answer": answer,
        "sources": sources,
        "model": model,
    }
