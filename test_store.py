
from src.ingestion import extract_text
from src.chunking import chunk_text
from src.embeddings import generate_embeddings
from src.retrieval import store_chunks

file_path = "data/uploads/Shrisha_Resume.pdf"

pages = extract_text(file_path)

all_chunks = []
all_metadata = []

for page in pages:

    chunks = chunk_text(page["text"])

    for chunk_index, chunk in enumerate(chunks):

        all_chunks.append(chunk)

        all_metadata.append({
            "source": "Shrisha_Resume.pdf",
            "page": page["page_number"],
            "chunk_index": chunk_index
        })

embeddings = generate_embeddings(all_chunks)

store_chunks(all_chunks, embeddings, all_metadata)

print("Total chunks stored:", len(all_chunks))
