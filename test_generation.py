
from src.retrieval import search_documents
from src.generation import generate_answer

question = "how many companies have I worked at"

print("Searching documents...")

retrieved_chunks = search_documents(question, top_k=3)

print("Generating answer...")

answer = generate_answer(question, retrieved_chunks)

print("\nAI ANSWER:\n")
print(answer)
