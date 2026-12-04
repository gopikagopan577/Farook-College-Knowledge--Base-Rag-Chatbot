
from operator import itemgetter

from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import (
    RunnablePassthrough,
    RunnableLambda
)

from rag_pipeline.retrieval import (
    create_retriever,
    create_query_rewriter
)
from prompts.rag_prompt import get_rag_prompt
from llm.groq_model import get_groq_model
from memory.chat_memory import get_session_history


def format_documents(documents):
    formatted_text = []

    for document in documents:
        page = document.metadata.get("page", 0) + 1

        formatted_text.append(
            f"Source: {document.metadata.get('file_name', 'Unknown')}\n"
            f"Page: {page}\n"
            f"Content: {document.page_content}"
        )

    return "\n\n".join(formatted_text)


def format_sources(documents):
    sources = []

    for document in documents:
        source = {
            "file_name": document.metadata.get("file_name", "Unknown"),
            "page": document.metadata.get("page", 0) + 1
        }

        if source not in sources:
            sources.append(source)

    return sources


def create_rag_chain():
    retriever = create_retriever()
    llm = get_groq_model()
    prompt = get_rag_prompt()
    query_rewriter = create_query_rewriter(llm)

    rewrite_input = {
        "question": itemgetter("question"),
        "chat_history": itemgetter("chat_history")
    }

    retrieval_chain = (
        rewrite_input
        | query_rewriter
        | retriever
    )

    answer_chain = (
        {
            "context": itemgetter("retrieved_docs")
            | RunnableLambda(format_documents),

            "question": itemgetter("question"),
            "chat_history": itemgetter("chat_history")
        }
        | prompt
        | llm
        | StrOutputParser()
    )

    rag_chain = (
        RunnablePassthrough.assign(
            retrieved_docs=retrieval_chain
        )
        .assign(
            sources=itemgetter("retrieved_docs")
            | RunnableLambda(format_sources)
        )
        .assign(
            answer=answer_chain
        )
    )

    return rag_chain


def generate_answer(question, rag_chain, session_id):
    history = get_session_history(session_id)

    response = rag_chain.invoke({
        "question": question,
        "chat_history": history
    })

    history.append(HumanMessage(content=question))
    history.append(AIMessage(content=response["answer"]))

    return response
