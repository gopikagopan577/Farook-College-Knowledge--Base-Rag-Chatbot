
from pydantic import BaseModel, Field


class QuestionRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=1,
        description="Student's question"
    )
    session_id: str = Field(
        default="student_001",
        min_length=1
    )


class SourceDocument(BaseModel):
    file_name: str
    page: int


class QuestionResponse(BaseModel):
    answer: str
    sources: list[SourceDocument]
