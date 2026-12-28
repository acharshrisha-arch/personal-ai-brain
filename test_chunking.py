from src.ingestion import extract_text_from_pdf
from src.chunking import chunk_text

pages = extract_text_from_pdf(
    "data/uploads/Shrisha_Resume.pdf"
)

for page in pages:

    chunks = chunk_text(page["text"])

    print(f"\nPage: {page['page_number']}")
    print(f"Number of chunks: {len(chunks)}")

    for i, chunk in enumerate(chunks):

        print(f"\nChunk {i + 1}:")
        print(chunk[:200])



