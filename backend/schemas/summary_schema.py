from pydantic import BaseModel


class SummaryRequest(BaseModel):
    summary_type: str = "short"


class SummaryResponse(BaseModel):
    summary: str