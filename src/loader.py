from pathlib import Path
from typing import List
from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from src.config import CHUNK_SIZE, CHUNK_OVERLAP, DATA_DIR

def load_and_split_documents(data_dir: Path) -> List[Document]:
    """ Scan the data directory for pdfs, load them and splits into chunks """
    pdf_files = list(data_dir.glob("*.pdf"))
    if not pdf_files:
      print(f"No PDF files found in {data_dir}. Please add some PDF files to the directory.")
      return []
    
    all_docs = []
    for pdf_paths in pdf_files:
      print(f"Loading {pdf_paths.name}")
      loader = PyMuPDFLoader(str(pdf_paths))
      all_docs.extend(loader.load())

    text_splitter = RecursiveCharacterTextSplitter(chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP)

    splits = text_splitter.split_documents(all_docs)
    print(f"✂️ Created {len(splits)} chunks from {len(pdf_files)} document(s).")
    return splits
