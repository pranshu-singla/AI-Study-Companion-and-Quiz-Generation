from fastapi import APIRouter

from backend.schemas.evaluation_schema import (
    EvaluationRequest,
    EvaluationResponse
)

from backend.services.evaluation_service import evaluate_answers

router = APIRouter()


@router.post(
    "/evaluate",
    response_model=EvaluationResponse
)
def evaluate(data: EvaluationRequest):

    result = evaluate_answers(data.answers)

    return result