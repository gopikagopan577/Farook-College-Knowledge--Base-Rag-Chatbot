def get_retriever(vector_store, k=8):
    """
    Create a retriever to find relevant document chunks.
    """

    retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": k}
    )

    return retriever