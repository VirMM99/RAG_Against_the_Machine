from uuid import uuid4
from pydantic import BaseModel, Field

class MinimalSource(BaseModel):
    file_path: str
    first_character_index: int
    last_character_index: int

class UnansweredQuestion(BaseModel):
    """Each new question will automatically receive a unique identifier if we don’t provide one.
        uuid4() generates that identifier and str() converts it into text """
    question_id: str = Field(
        default_factory=lambda: str(uuid4())
    )
    question: str

class AnsweredQuestion(UnansweredQuestion):
    sources: list[MinimalSource]
    answer: str

class RagDataset(BaseModel):
    rag_questions: list[AnsweredQuestion | UnansweredQuestion]

class MinimalSearchResults(BaseModel):
    question_id: str
    question: str
    retrieved_sources: list[MinimalSource]

class MinimalAnswer(MinimalSearchResults):
    answer: str

class StudentSearchResults(BaseModel):
    search_results: list[MinimalSearchResults]
    k: int

class StudentSearchResultsAndAnswers(BaseModel):
    search_results: list[MinimalAnswer]
    k: int