
import pymupdf
from docx import Document
from pathlib import Path


def extract_text(file_path):

    file_path = Path(file_path)
    extension = file_path.suffix.lower()

    pages = []

    if extension == ".pdf":

        document = pymupdf.open(file_path)

        for page_number, page in enumerate(document):
            pages.append({
                "page_number": page_number + 1,
                "text": page.get_text()
            })

        document.close()

    elif extension == ".docx":

        document = Document(file_path)

        text = "\n".join(
            paragraph.text
            for paragraph in document.paragraphs
            if paragraph.text.strip()
        )

        pages.append({
            "page_number": 1,
            "text": text
        })

    elif extension == ".txt":

        text = file_path.read_text(encoding="utf-8")

        pages.append({
            "page_number": 1,
            "text": text
        })

    else:
        raise ValueError(f"Unsupported file type: {extension}")

    return pages


