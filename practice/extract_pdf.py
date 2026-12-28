#!/usr/bin/env python3
"""Extract NEC model question PDFs to markdown.

Sources:
  https://nec.gov.np/uploads/Model%20Question%20Registration/model-question-AExE-Electronics-Communication.pdf
  https://nec.gov.np/uploads/Model%20Question%20Registration/model-question-ACtE-Computer.pdf

Usage: python3 extract_pdf.py  (run from the practice/ directory)
"""
import re
import sys
from pathlib import Path

from pypdf import PdfReader

BASE = Path(__file__).resolve().parent

JOBS = [
    {
        "pdf": BASE.parent / "official-papers" / "model-question-AExE-Electronics-Communication.pdf",
        "out": BASE / "official-model-AExE.md",
        "url": "https://nec.gov.np/uploads/Model%20Question%20Registration/model-question-AExE-Electronics-Communication.pdf",
        "title": "NEC Registration Exam Model Question — AExE (Electronics & Communication Engineering)",
    },
    {
        "pdf": BASE.parent / "official-papers" / "model-question-ACtE-Computer.pdf",
        "out": BASE / "official-model-ACtE.md",
        "url": "https://nec.gov.np/uploads/Model%20Question%20Registration/model-question-ACtE-Computer.pdf",
        "title": "NEC Registration Exam Model Question — ACtE (Computer Engineering)",
    },
]

# Artifacts seen in the raw PDF text: page markers like "Page 5" / "Page 5 of 14"
PAGE_MARKER = re.compile(r"^\s*Page\s+\d+(?:\s+of\s+\d+)?\s*$", re.MULTILINE)
# Collapse 3+ blank lines into one
MULTI_BLANK = re.compile(r"\n{3,}", re.MULTILINE)
# Trailing whitespace per line
TRAILING_WS = re.compile(r"[ \t]+$", re.MULTILINE)
# Question numbers like "1)" at line start — normalize "1 )" -> "1)"
QNUM = re.compile(r"^(\d+)\s+\)", re.MULTILINE)


def extract(job: dict) -> None:
    reader = PdfReader(job["pdf"])
    parts = []
    for i, page in enumerate(reader.pages, 1):
        text = page.extract_text() or ""
        parts.append(f"<!-- page {i} -->")
        parts.append(text)
    body = "\n".join(parts)
    body = PAGE_MARKER.sub("", body)
    body = TRAILING_WS.sub("", body)
    body = MULTI_BLANK.sub("\n\n", body)
    header = (
        f"# {job['title']}\n\n"
        f"> **Source:** {job['url']}\n"
        f"> **Pages:** {len(reader.pages)}\n"
        f"> Extracted with pypdf via `practice/extract_pdf.py`.\n"
        f"> 100 multiple-choice questions × 1 mark, 2 hours, pass mark 50%, no negative marking.\n\n"
    )
    job["out"].write_text(header + body)
    print(f"wrote {job['out'].name}: {job['out'].stat().st_size} bytes, {len(reader.pages)} pages")


def main() -> None:
    for job in JOBS:
        if not job["pdf"].exists():
            print(f"MISSING: {job['pdf']}", file=sys.stderr)
            sys.exit(1)
        extract(job)


if __name__ == "__main__":
    main()