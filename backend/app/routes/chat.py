from fastapi import APIRouter
from pydantic import BaseModel
from fastapi import APIRouter, HTTPException
from app.services.llm_service import LLMServiceError
from app.services.rag_service import answer_question

router = APIRouter()


class ChatRequest(BaseModel):
    question: str


@router.post("/chat")
def chat(request: ChatRequest):

    try:
        result = answer_question(request.question)
        return result

    except LLMServiceError as e:
        raise HTTPException(
            status_code=502,
            detail=str(e)
        )