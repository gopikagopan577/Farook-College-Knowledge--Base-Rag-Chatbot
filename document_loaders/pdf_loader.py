from langchain_community.document_loaders import PyPDFLoader


def load_pdf(file_path):
    """
    Load text and metadata from a PDF document.

    Args:
        file_path (str): Path to the PDF file.

    Returns:
        list: List of LangChain Document objects.
    """

    loader = PyPDFLoader(file_path)
    documents = loader.load()

    return documents