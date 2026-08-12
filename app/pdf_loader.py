from pathlib import Path
import pymupdf


def chunk_text(text: str, chunk_size: int = 1000, overlap: int = 150):
    """Split text into overlapping chunks."""
    text = " ".join(text.split())

    if not text:
        return []

    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end >= len(text):
            break

        start = end - overlap

    return chunks


def load_pdfs(pdf_directory: str):
    documents = []

    pdf_files = sorted(Path(pdf_directory).glob("*.pdf"))

    if not pdf_files:
        raise FileNotFoundError(
            f"No PDF files found in {pdf_directory}"
        )

    for pdf_path in pdf_files:
        doc = pymupdf.open(pdf_path)

        for page_number, page in enumerate(doc, start=1):
            text = page.get_text("text").strip()

            if not text:
                continue

            chunks = chunk_text(text)

            for chunk in chunks:
                documents.append({
                    "document_name": pdf_path.name,
                    "page_number": page_number,
                    "text": chunk,
                })

        doc.close()

    return documents