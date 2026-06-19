import html
import logging
import os
import uuid

from dotenv import load_dotenv
from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

from src.answer_question import answer_question as _answer_question

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)

app = FastAPI(title="RAGForge")
templates = Jinja2Templates(directory="api/templates")

sessions: dict[str, list[dict]] = {}


@app.on_event("startup")
def on_startup():
    logger.info("RAGForge API starting …")
    from src.qdrant_factory import get_client
    get_client()
    logger.info("Qdrant ready.")

    from src.retrieve_chunks import get_embedding_model
    get_embedding_model()
    logger.info("Embedding model ready.")


def _msg_html(role: str, content: str, sources: list[dict] | None = None, model: str | None = None) -> str:
    body = html.escape(content)
    parts = [f'<div class="msg {role}"><div class="content">{body}</div>']
    if sources is not None:
        items = "".join(
            f'<li>{html.escape(s["source_file_name"])} (score: {s["score"]:.2f})</li>'
            for s in sources
        )
        parts.append(f'<details class="sources"><summary>Sources ({len(sources)})</summary><ul>{items}</ul></details>')
    if model:
        parts.append(f'<div class="model-tag">{html.escape(model)}</div>')
    parts.append("</div>")
    return "".join(parts)


@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    session_id = str(uuid.uuid4())[:8]
    return templates.TemplateResponse(
        request, "index.html", {"session_id": session_id}
    )


@app.post("/ask", response_class=HTMLResponse)
def ask(
    question: str = Form(...),
    session_id: str = Form(...),
):
    if session_id not in sessions:
        sessions[session_id] = []

    result = _answer_question(
        question=question,
        history=sessions[session_id],
        top_k=5,
    )

    sessions[session_id].append({"role": "user", "content": question})
    sessions[session_id].append({"role": "assistant", "content": result["answer"]})

    return (
        _msg_html("user", question)
        + _msg_html("assistant", result["answer"], result["sources"], result["model"])
    )


class AskJSONRequest(BaseModel):
    question: str


@app.post("/api/ask")
def ask_api(body: AskJSONRequest):
    result = _answer_question(question=body.question, history=None, top_k=5)
    return JSONResponse(content=result)
