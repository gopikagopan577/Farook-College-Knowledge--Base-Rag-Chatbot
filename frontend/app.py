
import streamlit as st
import requests
import uuid

# API configuration
API_URL = "http://127.0.0.1:8000/ask"

# Page configuration
st.set_page_config(
    page_title="Farook College Knowledge Assistant",
    page_icon="🎓",
    layout="wide"
)

# Session state
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

if "messages" not in st.session_state:
    st.session_state.messages = []


# Page heading
st.title("🎓 Farook College Knowledge Assistant")

st.caption(
    "Ask questions about admissions, academic regulations, "
    "examinations and college policies."
)

st.divider()


# Sidebar
with st.sidebar:
    st.header("About")

    st.write(
        "This assistant uses Retrieval-Augmented Generation "
        "(RAG) to answer questions using Farook College documents."
    )

    st.divider()

    st.subheader("Example questions")

    st.markdown("""
    - What are the admission requirements?
    - What are the college fees?
    - What are the examination regulations?
    - What is the attendance requirement?
    """)

    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.session_state.session_id = str(uuid.uuid4())
        st.rerun()


# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if message.get("sources"):
            with st.expander("View sources"):
                for source in message["sources"]:
                    st.write(
                        f"📄 {source['file_name']} "
                        f"— Page {source['page']}"
                    )


# Chat input
question = st.chat_input("Ask your question about Farook College...")


if question:
    # Display student question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    # Generate assistant response
    with st.chat_message("assistant"):
        with st.spinner("Searching college documents..."):

            try:
                response = requests.post(
                    API_URL,
                    json={
                        "question": question,
                        "session_id": st.session_state.session_id
                    },
                    timeout=180
                )

                response.raise_for_status()

                result = response.json()

                answer = result["answer"]
                sources = result.get("sources", [])

                st.markdown(answer)

                if sources:
                    with st.expander("View sources"):
                        for source in sources:
                            st.write(
                                f"📄 {source['file_name']} "
                                f"— Page {source['page']}"
                            )

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except requests.exceptions.RequestException as error:
                st.error(
                    "Unable to connect to the backend. "
                    "Please check whether FastAPI is running."
                )
                st.caption(str(error))
