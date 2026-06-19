import re
import logging

from pathlib import Path

import pypdf
import docx
import markdown
from bs4 import BeautifulSoup

logger = logging.getLogger(__name__)

CATEGORY_MAP = {
    "sop": "SOPs",
    "incident": "Incident reports",
    "runbook": "Deployment runbooks",
    "onboard": "Onboarding guides",
    "meeting": "Meeting notes",
    "arch": "Architecture notes",
    "troubleshoot": "Troubleshooting guides",
    "datapipeline": "Data pipeline documentation",
    "backup": "Backup and recovery procedures",
    "checklist": "Operational checklists",
}

FILENAME_RE = re.compile(
    r"^(?P<short>[a-z]+)-(?P<date>\d{4}-\d{2}-\d{2})-(?P<ver>v\d(?:-final)?)-(?P<topic>.+)$"
)


def _parse_filename(file_path: str) -> dict:
    stem = Path(file_path).stem
    m = FILENAME_RE.match(stem)
    if m:
        short = m.group("short")
        return {
            "document_id": stem,
            "category": CATEGORY_MAP.get(short, "Unknown"),
            "version": m.group("ver"),
        }
    return {
        "document_id": stem,
        "category": "Unknown",
        "version": "Unknown",
    }


def parse_pdf(file_path: str) -> dict:
    info = _parse_filename(file_path)
    parts: list[str] = []
    with open(file_path, "rb") as f:
        reader = pypdf.PdfReader(f)
        for page in reader.pages:
            text = page.extract_text()
            if text:
                parts.append(text)
    raw_text = "\n".join(parts)
    return {
        "document_id": info["document_id"],
        "file_name": Path(file_path).name,
        "file_path": file_path,
        "file_type": "pdf",
        "category": info["category"],
        "version": info["version"],
        "raw_text": raw_text,
        "word_count": len(raw_text.split()),
        "metadata": {"page_count": len(reader.pages)},
    }


def parse_docx(file_path: str) -> dict:
    info = _parse_filename(file_path)
    doc = docx.Document(file_path)
    parts = [p.text for p in doc.paragraphs]
    raw_text = "\n".join(parts)
    return {
        "document_id": info["document_id"],
        "file_name": Path(file_path).name,
        "file_path": file_path,
        "file_type": "docx",
        "category": info["category"],
        "version": info["version"],
        "raw_text": raw_text,
        "word_count": len(raw_text.split()),
        "metadata": {"paragraph_count": len(doc.paragraphs)},
    }


def parse_md(file_path: str) -> dict:
    info = _parse_filename(file_path)
    raw_md = Path(file_path).read_text(encoding="utf-8")
    html = markdown.markdown(raw_md)
    raw_text = BeautifulSoup(html, "html.parser").get_text()
    return {
        "document_id": info["document_id"],
        "file_name": Path(file_path).name,
        "file_path": file_path,
        "file_type": "md",
        "category": info["category"],
        "version": info["version"],
        "raw_text": raw_text,
        "word_count": len(raw_text.split()),
        "metadata": {},
    }


def parse_txt(file_path: str) -> dict:
    info = _parse_filename(file_path)
    raw_text = Path(file_path).read_text(encoding="utf-8")
    return {
        "document_id": info["document_id"],
        "file_name": Path(file_path).name,
        "file_path": file_path,
        "file_type": "txt",
        "category": info["category"],
        "version": info["version"],
        "raw_text": raw_text,
        "word_count": len(raw_text.split()),
        "metadata": {},
    }


PARSER_MAP = {
    ".pdf": parse_pdf,
    ".docx": parse_docx,
    ".md": parse_md,
    ".txt": parse_txt,
}


def parse_document(file_path: str) -> dict | None:
    ext = Path(file_path).suffix.lower()
    parser = PARSER_MAP.get(ext)
    if parser is None:
        logger.warning("Skipping unsupported file type '%s': %s", ext, file_path)
        return None
    return parser(file_path)
