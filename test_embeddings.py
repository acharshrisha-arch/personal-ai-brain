from src.ingestion import extract_text_from_pdf
from src.chunking import chunk_text
from src.embeddings import generate_embeddings


# Extract resume text
pages = extract_text_from_pdf(
    "data/uploads/Shrisha_Resume.pdf"
)

# Create chunks
all_chunks = []

for page in pages:
    chunks = chunk_text(page["text"])
    all_chunks.extend(chunks)


# Generate embeddings
embeddings = generate_embeddings(all_chunks)


# Display results
print("Total chunks:", len(all_chunks))
print("Total embeddings:", len(embeddings))

for i, embedding in enumerate(embeddings):

    print(f"\nChunk {i + 1}")
    print("Vector dimensions:", len(embedding))
    print("First 10 values:", embedding[:10])
