from fastapi import APIRouter
from pydantic import BaseModel
from app.ai.chatbot import generate_reply

router = APIRouter()

class ChatRequest(BaseModel):
    message: str

@router.post("/")
def chat(req: ChatRequest):
    reply = generate_reply(req.message)
    return {"reply": reply}