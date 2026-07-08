from pydantic import BaseModel
from typing import List


class QuizRequest(BaseModel):
    num_questions: int = 5


class QuizQuestion(BaseModel):
    question: str
    options: List[str]
    answer: str


class QuizResponse(BaseModel):
    quiz: List[QuizQuestion]