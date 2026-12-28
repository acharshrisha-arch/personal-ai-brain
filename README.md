# Personal AI Brain 🧠

A local AI-powered knowledge assistant that lets you ask questions about your personal documents using Retrieval-Augmented Generation (RAG).

## Features

- Extracts text from PDF, DOCX and TXT files.
- Splits documents into smaller chunks.
- Generates embeddings using Ollama.
- Stores and searches embeddings using ChromaDB.
- Retrieves relevant information based on user questions.
- Generates answers using a local LLM.
- Provides source references in answers.

## Tech Stack

- Python
- Streamlit
- Ollama
- Llama 3.2
- Nomic Embed Text
- ChromaDB
- PyMuPDF

## How It Works

1. Documents are converted into text.
2. Text is split into smaller chunks.
3. Each chunk is converted into a vector embedding.
4. Embeddings are stored in ChromaDB.
5. A user asks a question.
6. Relevant chunks are retrieved using semantic search.
7. The LLM generates an answer grounded in the retrieved context.

## Setup

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd personal-ai-brain
