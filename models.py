from pydantic import BaseModel


class ChatRequest(BaseModel):
    message: str
    user_id: str = "default"
    current_screen: str = "dashboard"


class ChatResponse(BaseModel):
    reply: str
