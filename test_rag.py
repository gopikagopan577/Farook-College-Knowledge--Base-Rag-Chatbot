from rag_pipeline.generation import create_rag_chain, generate_answer


# Create the conversational RAG chain
rag_chain = create_rag_chain()

# Use one session ID for this conversation
session_id = "student_001"

# Ask the first question
question1 = "What are the admission requirements at Farook College?"

answer1 = generate_answer(
    question1,
    rag_chain,
    session_id
)

print("\nStudent:", question1)
print("\nChatbot:", answer1)


# Ask a follow-up question
question2 = "What about the fees?"

answer2 = generate_answer(
    question2,
    rag_chain,
    session_id
)

print("\nStudent:", question2)
print("\nChatbot:", answer2)