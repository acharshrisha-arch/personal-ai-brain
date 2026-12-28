
import ollama


def generate_answer(question, retrieved_chunks):

    if not retrieved_chunks:
        return "I couldn't find relevant information in your documents."

    context_parts = []

    for i, chunk in enumerate(retrieved_chunks):

        source = chunk["metadata"]["source"]
        page = chunk["metadata"]["page"]

        context_parts.append(
            f"""
            [Source {i + 1}]
            Document: {source}
            Page: {page}

            Content:
            {chunk["content"]}
            """
        )

    context = "\n\n".join(context_parts)

    prompt = f"""
    You are a personal knowledge assistant.

    Answer the user's question using ONLY the
    information provided in the context below.

    Instructions:
    1. Do not make up information.
    2. If the answer is not in the context, say so.
    3. Keep your answer clear and concise.
    4. Cite supporting information using [Source 1],
       [Source 2], etc.

    CONTEXT:
    {context}

    USER QUESTION:
    {question}

    ANSWER:
    """

    response = ollama.generate(
        model="llama3.2",
        prompt=prompt
    )

    return response["response"]
