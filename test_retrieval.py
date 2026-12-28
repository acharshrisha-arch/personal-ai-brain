from src.retrieval import search_documents

question = "What experience do I have in reducing customer churn?"

results = search_documents(question, top_k=2)

for i, document in enumerate(results["documents"][0]):

    print(f"\nResult {i + 1}")
    print("Source:", results["metadatas"][0][i]["source"])
    print("Page:", results["metadatas"][0][i]["page"])
    print("Content:", document[:500])

