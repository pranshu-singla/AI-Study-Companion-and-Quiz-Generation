from fastapi import APIRouter
from pydantic import BaseModel

from backend.services.chat_service import ask_question

router = APIRouter()


class ChatRequest(BaseModel):
    question: str


@router.post("/chat")
def chat(data: ChatRequest):

    answer = ask_question(data.question)

    return {
        "answer": answer
    }