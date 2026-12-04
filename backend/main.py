
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from backend.schemas import QuestionRequest, QuestionResponse
from rag_pipeline.generation import (
    create_rag_chain,
    generate_answer
)

app = FastAPI(
    title="Farook College Knowledge Assistant",
    description="RAG-based college information assistant",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

rag_chain = None


@app.on_event("startup")
def startup_event():
    global rag_chain
    rag_chain = create_rag_chain()


@app.get("/")
def home():
    return {
        "message": "Farook College Knowledge Assistant API is running"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/ask", response_model=QuestionResponse)
def ask_question(request: QuestionRequest):
    try:
        if rag_chain is None:
            raise HTTPException(
                status_code=503,
                detail="RAG system is not ready"
            )

        result = generate_answer(
            request.question,
            rag_chain,
            request.session_id
        )

        return QuestionResponse(
            answer=result["answer"],
            sources=result["sources"]
        )

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
