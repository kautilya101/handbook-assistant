import sys
from src.config import DATA_DIR, VECTOR_STORE_DIR
from src.loader import load_and_split_documents
from src.vector_store import initialize_vector_store
from src.rag_chain import build_rag_chain

def ingest_data():
    """Handles ingestion of new documents into vector storage."""
    splits = load_and_split_documents(DATA_DIR)
    if splits:
        vectorstore = initialize_vector_store(splits=splits)
        print("Ingestion complete!")
        return vectorstore
    return None

def query_assistant(vectorstore, question: str):
    """Runs a query against the RAG assistant."""
    chain = build_rag_chain(vectorstore)
    print(f"\n Question: {question}")
    response = chain.invoke(question)
    print("\n Answer:")
    print(response)


def start_interactive_session(vectorstore):
    """Starts an interactive session for user queries."""
    print("\nInteractive session started. Type 'exit' to quit.")
    while True:
        user_input = input("\nEnter your question: ")
        if user_input.lower() == 'exit':
            print("Exiting interactive session.")
            break
        query_assistant(vectorstore, user_input)

if __name__ == "__main__":
    # 1. Load data and initialize vector store
    # (If disk vector store exists and you don't want to re-ingest, set ingest=False)
    has_existing_db = any(VECTOR_STORE_DIR.iterdir())
    
    if not has_existing_db:
        print("First-time setup: Ingesting documents...")
        vectorstore = ingest_data()
    else:
        print("⚡ Persistent DB found. Skipping ingestion...")
        vectorstore = initialize_vector_store()

    if not vectorstore:
        print("Setup failed. Place a PDF inside 'data/raw/' and rerun.")
        sys.exit(1)

    start_interactive_session(vectorstore)