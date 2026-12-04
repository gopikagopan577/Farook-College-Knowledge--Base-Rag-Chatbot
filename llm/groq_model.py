from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv


def get_groq_model():
    """
    Initialize and return the Groq language model.
    """

    load_dotenv()

    groq_api_key = os.getenv("GROQ_API_KEY")

    if not groq_api_key:
        raise ValueError("GROQ_API_KEY not found in .env file.")

    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0,
        api_key=groq_api_key
    )

    return llm