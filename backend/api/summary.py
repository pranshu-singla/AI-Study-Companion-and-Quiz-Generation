from fastapi import APIRouter

from backend.schemas.summary_schema import (
    SummaryRequest,
    SummaryResponse
)

from backend.services.summary_service import generate_summary

router = APIRouter()

@router.post(
    "/summary",
    response_model=SummaryResponse
)
def summary(data: SummaryRequest):

    result = generate_summary(
        data.summary_type
    )

    return {
        "summary": result
    }