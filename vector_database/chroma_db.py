from langchain_chroma import Chroma


def get_vector_store(documents, embedding_model):
    """
    Create a ChromaDB vector store and store document chunks.
    """

    vector_store = Chroma.from_documents(
        documents=documents,
        embedding=embedding_model,
        persist_directory="data/chroma_db",
        collection_name="farook_college_documents"
    )

    return vector_store