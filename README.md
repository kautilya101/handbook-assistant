# Handbook Assistant

Handbook Assistant is a local Retrieval-Augmented Generation (RAG) application that answers questions about employee handbook PDFs.

It loads PDF documents, splits them into searchable chunks, stores embeddings in ChromaDB, and generates answers through an Ollama model.

## Features

- Loads PDF files from `data/raw/`
- Splits documents into overlapping text chunks
- Creates embeddings with `all-MiniLM-L6-v2`
- Stores and retrieves vectors with ChromaDB
- Uses the Ollama `gemma4:e4b` chat model
- Runs in an interactive terminal session

## Requirements

- Python 3.10 or newer
- [Ollama](https://ollama.com/)
- Enough disk space for Python dependencies and embedding models

## Setup

1. Clone the repository and enter the project directory:

   ```bash
   git clone <repository-url>
   cd handbook-assistant
   ```

2. Create and activate a virtual environment:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start Ollama and download the configured model:

   ```bash
   ollama pull gemma4:e4b
   ollama serve
   ```

   Keep Ollama running while using the application.

5. Add one or more PDF handbooks to:

   ```text
   data/raw/
   ```

## Usage

Run the application from the project root:

```bash
python main.py
```

On the first run, the application:

1. Loads PDFs from `data/raw/`
2. Splits the text into chunks
3. Creates embeddings
4. Persists the ChromaDB collection in `vectorstore/`

It then opens an interactive prompt:

```text
Enter your question:
```

Type `exit` to stop the session.

Subsequent runs reuse the existing `vectorstore/` database and skip ingestion. Remove `vectorstore/` to rebuild the vector store after changing or adding source PDFs.

## Project Structure

```text
.
├── main.py                 # Application entry point
├── requirements.txt        # Python dependencies
├── data/
│   └── raw/                # Source PDF documents
├── src/
│   ├── config.py           # Paths and model settings
│   ├── loader.py           # PDF loading and text splitting
│   ├── rag_chain.py        # Retrieval and answer generation chain
│   └── vector_store.py     # Embedding and ChromaDB setup
└── vectorstore/            # Persisted vector database
```

## Configuration

The default configuration is in `src/config.py`:

- Embedding model: `all-MiniLM-L6-v2`
- Chunk size: `2000`
- Chunk overlap: `200`
- Chroma collection: `vanilla_rag_collection`
- Ollama model: `gemma4:e4b`
- Ollama context window: `8192`

## Troubleshooting

### No PDFs found

Confirm that at least one `.pdf` file is present in `data/raw/`.

### Ollama model unavailable

Download it and verify that the Ollama service is running:

```bash
ollama pull gemma4:e4b
ollama list
ollama serve
```

### Rebuild the vector store

After replacing the source documents, remove the generated database and restart:

```bash
rm -rf vectorstore
python main.py
```
