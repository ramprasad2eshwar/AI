"""Parse PDF/DOCX contracts into plain text or Markdown."""

from __future__ import annotations

from pathlib import Path
from typing import Iterable

import docx
import pdfplumber

SUPPORTED_INPUTS = {".pdf", ".docx"}
SUPPORTED_OUTPUTS = {".txt", ".md"}


def _extract_pdf_text(path: Path) -> str:
    lines: list[str] = []
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text() or ""
            if page_text:
                lines.append(page_text)
    return "\n\n".join(lines).strip()


def _extract_docx_text(path: Path) -> str:
    document = docx.Document(path)
    paragraphs: Iterable[str] = (paragraph.text for paragraph in document.paragraphs)
    return "\n".join([text for text in paragraphs if text.strip()]).strip()


def parse_document(input_path: str, output_path: str) -> Path:
    input_file = Path(input_path)
    output_file = Path(output_path)

    if input_file.suffix.lower() not in SUPPORTED_INPUTS:
        raise ValueError(f"Unsupported input type: {input_file.suffix}")
    if output_file.suffix.lower() not in SUPPORTED_OUTPUTS:
        raise ValueError(f"Unsupported output type: {output_file.suffix}")

    if input_file.suffix.lower() == ".pdf":
        content = _extract_pdf_text(input_file)
    else:
        content = _extract_docx_text(input_file)

    output_file.write_text(content, encoding="utf-8")
    return output_file


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Parse PDF/DOCX into .txt or .md")
    parser.add_argument("input", help="Path to input PDF or DOCX")
    parser.add_argument("output", help="Path to output .txt or .md")
    args = parser.parse_args()

    result = parse_document(args.input, args.output)
    print(f"Saved parsed text to {result}")
