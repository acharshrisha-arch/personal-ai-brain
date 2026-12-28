
import ollama


def generate_embeddings(texts):

    response = ollama.embed(
        model="nomic-embed-text",
        input=texts
    )

    return response["embeddings"]
