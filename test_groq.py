from llm.groq_model import get_groq_model

llm = get_groq_model()

response = llm.invoke(
    "Explain what a college prospectus is in two simple sentences."
)

print(response.content)