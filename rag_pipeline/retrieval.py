
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from embeddings.embedding_model import get_embedding_model
from retrievers.similarity_search import get_retriever

CHROMA_DIR = "data/chroma_db"
COLLECTION_NAME = "farook_college_documents"


def create_retriever():
    embedding_model = get_embedding_model()

    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embedding_model,
        persist_directory=CHROMA_DIR
    )

    return get_retriever(vector_store, k=8)


def create_query_rewriter(llm):
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """
            Rewrite the latest question as a standalone question
            using the conversation history.

            Do not answer the question.
            Preserve its original meaning.
            If it is already clear, return it unchanged.
            """
        ),
        ("placeholder", "{chat_history}"),
        ("human", "{question}")
    ])

    return prompt | llm | StrOutputParser()
