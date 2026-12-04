from pathlib import Path
import chromadb

from document_loaders.pdf_loader import load_pdf
from text_processing.text_cleaning import clean_text
from text_splitters.recursive_splitter import split_documents
from embeddings.embedding_model import get_embedding_model
from vector_database.chroma_db import get_vector_store


# Project paths
DOCUMENTS_DIR = Path("data/documents")
CHROMA_DIR = Path("data/chroma_db")
COLLECTION_NAME = "farook_college_documents"


def load_all_documents():
    """
    Load all PDF documents from the documents folder.
    """

    documents = []

    pdf_files = list(DOCUMENTS_DIR.rglob("*.pdf"))

    if not pdf_files:
        raise FileNotFoundError(
            "No PDF documents found in data/documents."
        )

    for pdf_file in pdf_files:
        print(f"Loading: {pdf_file.name}")

        loaded_documents = load_pdf(str(pdf_file))

        for document in loaded_documents:
            document.page_content = clean_text(
                document.page_content
            )

            document.metadata["source"] = str(pdf_file)
            document.metadata["file_name"] = pdf_file.name
            document.metadata["file_type"] = "PDF"

            if document.page_content:
                documents.append(document)

    return documents


def create_index():
    """
    Load, clean, split, embed and store documents in ChromaDB.
    """

    print("\nStarting document indexing...")

    # Step 1: Load documents
    documents = load_all_documents()
    print(f"Documents loaded: {len(documents)}")

    # Step 2: Split documents into chunks
    chunks = split_documents(documents)
    print(f"Total chunks generated: {len(chunks)}")

    # Step 3: Initialize embedding model
    embedding_model = get_embedding_model()

    # Step 4: Rebuild the collection to avoid duplicate chunks
    CHROMA_DIR.mkdir(parents=True, exist_ok=True)

    client = chromadb.PersistentClient(
        path=str(CHROMA_DIR)
    )

    existing_collections = [
        collection.name
        for collection in client.list_collections()
    ]

    if COLLECTION_NAME in existing_collections:
        client.delete_collection(
            name=COLLECTION_NAME
        )

    # Step 5: Store chunks in ChromaDB
    vector_store = get_vector_store(
        chunks,
        embedding_model
    )

    print("\nIndexing completed successfully!")
    print(f"Total chunks stored: {len(chunks)}")

    return vector_store


if __name__ == "__main__":
    create_index()