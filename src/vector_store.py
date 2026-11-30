from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from src.config import VECTOR_STORE_DIR, EMBEDDING_MODEL_NAME, COLLECTION_NAME

def get_embedding_function():
  """ Returns local huggingface embeddings"""
  return HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL_NAME)

def initialize_vector_store(splits=None):
  """ Initialize and loads ChromaDB vector store"""
  embeddings = get_embedding_function()

  if splits:
    print(f"Creating new vector store with {len(splits)} documents")
    vector_store = Chroma.from_documents(
      documents=splits,
      embedding=embeddings,
      persist_directory=str(VECTOR_STORE_DIR),
      collection_name=COLLECTION_NAME
    )
  else:
    print(f"Loading existing vector store from disk")
    vector_store = Chroma(
      persist_directory=str(VECTOR_STORE_DIR),
      embedding_function=embeddings,
      collection_name=COLLECTION_NAME
    )
  return vector_store

  