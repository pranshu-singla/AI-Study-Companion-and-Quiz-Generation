from fastapi import APIRouter

from backend.schemas.quiz_schema import QuizRequest
from backend.services.quiz_service import generate_quiz

router = APIRouter()


@router.post("/quiz")
def quiz(data: QuizRequest):

    quiz = generate_quiz(data.num_questions)

    return {
        "quiz": quiz
    }