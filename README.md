# Farook College Knowledge-Base Assistant

An AI-powered question-answering assistant that helps students find information from official Farook College documents using **Retrieval-Augmented Generation (RAG)**.

## 1. Project Overview

The Farook College Knowledge-Base Assistant is designed to answer student queries using information from official college documents.

Instead of manually searching through lengthy PDF documents, students can ask questions in natural language and receive relevant answers with source document names and page numbers.

The system uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from the college knowledge base and generate context-based responses using a Large Language Model (LLM).

## 2. Project Objectives

- Make college information easier for students to access.
- Reduce the time spent searching through multiple PDF documents.
- Provide answers based on official college documents.
- Display source document names and page numbers for reference.
- Support follow-up questions through conversational memory.

## 3. Documents Used

The knowledge base contains four Farook College PDF documents:

1. Farook College Admission Prospectus 2026–2027
2. Farook College Student Handbook 2025–2026
3. Farook College UG Academic Regulations 2019
4. Farook College Examination Manual

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | RAG workflow orchestration |
| Hugging Face | Text embedding generation |
| Sentence Transformers | `all-MiniLM-L6-v2` embedding model |
| ChromaDB | Vector database |
| Groq | Large Language Model inference |
| FastAPI | Backend API development |
| Streamlit | User interface |
| PyPDFLoader | PDF document loading |

## 5. Key Features

- **PDF Document Processing:** Loads and processes college PDF documents.
- **Text Cleaning:** Removes unnecessary spaces and formatting issues.
- **Text Chunking:** Splits documents into smaller, manageable text chunks.
- **Text Embeddings:** Converts text chunks into numerical vector representations.
- **Vector Database:** Stores document embeddings in ChromaDB.
- **Similarity Search:** Retrieves relevant document chunks based on user questions.
- **Question Rewriting:** Uses conversation history to understand follow-up questions.
- **Context-Based Answer Generation:** Generates answers using retrieved information.
- **Source References:** Provides source filenames and page numbers.
- **Conversational Memory:** Maintains temporary chat history for each session.
- **API Integration:** Provides an endpoint through FastAPI.
- **Interactive Interface:** Allows students to interact with the assistant through Streamlit.

## 6. Project Architecture

The project follows a modular structure, with separate folders for document loading, processing, embeddings, retrieval, generation, backend, and frontend.

```text
College Knowledge Base Assistant/
│
├── data/
│   ├── documents/
│   └── chroma_db/
│
├── document_loaders/
│   ├── __init__.py
│   └── pdf_loader.py
│
├── text_processing/
│   ├── __init__.py
│   └── text_cleaning.py
│
├── text_splitters/
│   ├── __init__.py
│   └── recursive_splitter.py
│
├── embeddings/
│   ├── __init__.py
│   └── embedding_model.py
│
├── vector_database/
│   ├── __init__.py
│   └── chroma_db.py
│
├── retrievers/
│   ├── __init__.py
│   └── similarity_search.py
│
├── prompts/
│   ├── __init__.py
│   └── rag_prompt.py
│
├── llm/
│   ├── __init__.py
│   └── groq_model.py
│
├── rag_pipeline/
│   ├── __init__.py
│   ├── indexing.py
│   ├── retrieval.py
│   └── generation.py
│
├── memory/
│   ├── __init__.py
│   └── chat_memory.py
│
├── backend/
│   ├── __init__.py
│   ├── main.py
│   └── schemas.py
│
├── frontend/
│   └── app.py
│
├── .env
├── .gitignore
└── requirements.txt
```

## 7. How the RAG Pipeline Works

The application follows these main stages:

### Stage 1: Document Loading

The PDF loader reads the college documents and extracts their text and metadata, including page information.

### Stage 2: Text Cleaning

The extracted text is cleaned to remove unnecessary spaces and formatting inconsistencies.

### Stage 3: Text Splitting

The documents are divided into smaller chunks using the Recursive Character Text Splitter.

### Stage 4: Embedding Generation

The Sentence Transformers model `all-MiniLM-L6-v2` converts the text chunks into 384-dimensional embeddings.

### Stage 5: Vector Storage

The embeddings and their corresponding document information are stored in ChromaDB.

### Stage 6: Information Retrieval

When a student asks a question, the system searches the vector database and retrieves the most relevant chunks using similarity search.

### Stage 7: Answer Generation

The retrieved information is passed to the Groq LLM along with the question and conversation history. The model generates a context-based answer.

### Stage 8: Source Display

The assistant returns the answer along with the relevant source document names and page numbers.

## 8. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/gopikagopan577/Farook-College-Knowledge--Base-Rag-Chatbot.git
```

### Step 2: Navigate to the Project Folder

```bash
cd Farook-College-Knowledge--Base-Rag-Chatbot
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Environment

For Windows:

```bash
.venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure the API Key

Create a `.env` file in the project root directory and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Do not upload your `.env` file or expose your API key publicly.

## 9. Running the Application

### Step 1: Build the Knowledge Base

Run the indexing script from the project root directory:

```bash
python -m rag_pipeline.indexing
```

This loads the PDF documents, processes the text, generates embeddings, and stores the chunks in ChromaDB.

Run indexing again only when you need to rebuild the knowledge base or update its documents.

### Step 2: Start the FastAPI Backend

```bash
uvicorn backend.main:app --reload
```

The backend will run at:

`http://127.0.0.1:8000`

To access the interactive API documentation, open:

`http://127.0.0.1:8000/docs`

### Step 3: Start the Streamlit Frontend

Open another terminal, activate the virtual environment, and run:

```bash
streamlit run frontend/app.py
```

The Streamlit application will open in your browser.

## 10. API Endpoint

The application provides the following main endpoint:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Checks whether the API is running |
| GET | `/health` | Checks API health |
| POST | `/ask` | Sends a question and receives an answer with sources |

Example request:

```json
{
    "question": "What is the admission procedure?",
    "session_id": "student_001"
}
```

The response contains the generated answer and its source document references.

## 11. Future Enhancements

- Add more official college documents.
- Improve retrieval accuracy and answer quality.
- Add document upload functionality.
- Implement persistent conversation history.
- Deploy the application to a cloud platform.
- Add authentication for students and administrators.

## 12. Conclusion

The Farook College Knowledge-Base Assistant demonstrates how Retrieval-Augmented Generation can be used to build a practical AI-powered information retrieval system.

By combining document processing, embeddings, vector search, Large Language Models, FastAPI, and Streamlit, the project provides an interactive way for students to access information from college documents.

---

**Developed as an AI and RAG-based project using Python, LangChain, ChromaDB, Groq, FastAPI, and Streamlit.**
