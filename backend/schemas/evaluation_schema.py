from pydantic import BaseModel
from typing import List


class UserAnswer(BaseModel):
    question: str
    user_answer: str
    correct_answer: str


class EvaluationRequest(BaseModel):
    answers: List[UserAnswer]


class EvaluationResponse(BaseModel):
    score: int
    total_questions: int
    feedback: str