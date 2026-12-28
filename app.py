
import streamlit as st

from src.retrieval import search_documents
from src.generation import generate_answer


st.set_page_config(
    page_title="Personal AI Brain",
    page_icon="🧠"
)

st.title("🧠 Personal AI Brain")

st.write("Ask questions about your uploaded documents.")


# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Accept user question
question = st.chat_input("Ask something about your documents...")


if question:

    # Display user question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    # Generate AI answer
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            retrieved_chunks = search_documents(
                question,
                top_k=3
            )

            answer = generate_answer(
                question,
                retrieved_chunks
            )

            st.markdown(answer)

    # Save assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
