from fastapi import APIRouter, Depends
from backend.shared import auth
from . import schemas, chat_manager

router = APIRouter()

@router.post("/chat", response_model=schemas.ChatResponse)
async def chat(
    message: schemas.ChatMessage, 
    current_user: dict = Depends(auth.get_current_user)
):
    response = await chat_manager.process_message(message.message, message.user_email)
    return {"response": response}
