
import hashlib
import chromadb

from src.embeddings import generate_embeddings


client = chromadb.PersistentClient(
    path="data/chroma_db"
)

collection = client.get_or_create_collection(
    name="personal_knowledge_v2",
    metadata={"hnsw:space": "cosine"}
)


def store_chunks(chunks, embeddings, metadata):

    ids = []

    for chunk, details in zip(chunks, metadata):

        unique_string = (
            f"{details['source']}-"
            f"{details['page']}-"
            f"{details['chunk_index']}-"
            f"{chunk}"
        )

        chunk_id = hashlib.sha256(
            unique_string.encode("utf-8")
        ).hexdigest()

        ids.append(chunk_id)

    collection.upsert(
        ids=ids,
        documents=chunks,
        embeddings=embeddings,
        metadatas=metadata
    )

    return len(chunks)


def search_documents(question, top_k=3):

    if collection.count() == 0:
        return []

    query_embedding = generate_embeddings([question])[0]

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(top_k, collection.count()),
        include=["documents", "metadatas", "distances"]
    )

    matches = []

    for i, document in enumerate(results["documents"][0]):

        matches.append({
            "content": document,
            "metadata": results["metadatas"][0][i],
            "distance": results["distances"][0][i]
        })

    return matches
