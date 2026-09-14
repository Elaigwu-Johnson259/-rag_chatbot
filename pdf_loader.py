"""
pdf_loader.py
-------------
Job: turn PDF files into a list of small text chunks we can search over.

Two steps happen here:
1. extract_text_from_pdf()  -> pulls raw text out of a PDF
2. chunk_text()             -> splits that text into overlapping pieces
"""

import os
from pypdf import PdfReader
import config


def extract_text_from_pdf(filepath: str) -> str:
    """Read a single PDF file and return all its text as one big string."""
    reader = PdfReader(filepath)
    pages_text = []
    for page in reader.pages:
        text = page.extract_text() or ""  # extract_text() can return None on blank pages
        pages_text.append(text)
    return "\n".join(pages_text)


def chunk_text(text: str, chunk_size: int = None, overlap: int = None) -> list[str]:
    """
    Split one long string into overlapping chunks.

    Example with chunk_size=10, overlap=3:
    "ABCDEFGHIJKLMNOP"
    -> ["ABCDEFGHIJ", "HIJKLMNOPQ"[:remaining], ...]

    The overlap means the end of one chunk repeats at the start of the
    next, so an idea that spans a chunk boundary isn't lost entirely.
    """
    chunk_size = chunk_size or config.CHUNK_SIZE
    overlap = overlap or config.CHUNK_OVERLAP

    chunks = []
    start = 0
    text_length = len(text)

    while start < text_length:
        end = start + chunk_size
        chunk = text[start:end].strip()
        if chunk:  # skip empty chunks (e.g. trailing whitespace)
            chunks.append(chunk)
        start += chunk_size - overlap  # move forward, but re-cover the overlap

    return chunks


def load_and_chunk_all_pdfs(data_dir: str = None) -> list[dict]:
    """
    Walk through every PDF in data_dir, extract its text, chunk it,
    and return a list of dicts like:
        {"text": "...", "source": "manual.pdf", "chunk_id": 3}

    Keeping the source filename attached to each chunk means later we
    can tell the user *which document* an answer came from.
    """
    data_dir = data_dir or config.DATA_DIR
    all_chunks = []

    pdf_files = [f for f in os.listdir(data_dir) if f.lower().endswith(".pdf")]
    if not pdf_files:
        raise FileNotFoundError(
            f"No PDFs found in '{data_dir}'. Drop some PDF files there first."
        )

    for filename in pdf_files:
        filepath = os.path.join(data_dir, filename)
        print(f"Reading {filename}...")
        text = extract_text_from_pdf(filepath)
        chunks = chunk_text(text)

        for i, chunk in enumerate(chunks):
            all_chunks.append({
                "text": chunk,
                "source": filename,
                "chunk_id": i,
            })

        print(f"  -> {len(chunks)} chunks")

    return all_chunks
