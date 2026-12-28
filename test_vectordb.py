from src.ingestion import extract_text_from_pdf
from src.chunking import chunk_text
from src.embeddings import generate_embeddings
from src.retrieval import store_chunks


# Extract PDF
pages = extract_text_from_pdf(
    "data/uploads/Shrisha_Resume.pdf"
)

all_chunks = []
all_metadata = []

# Create chunks and metadata
for page in pages:

    chunks = chunk_text(page["text"])

    for chunk in chunks:

        all_chunks.append(chunk)

        all_metadata.append({
            "source": "Shrisha_Resume.pdf",
            "page": page["page_number"]
        })


# Generate embeddings
embeddings = generate_embeddings(all_chunks)


# Store in ChromaDB
store_chunks(
    all_chunks,
    embeddings,
    all_metadata
)

