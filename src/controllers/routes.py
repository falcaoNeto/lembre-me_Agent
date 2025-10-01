from fastapi import APIRouter
from src.services.agent_service import AgentService
from src.schemas.schema import Message

router = APIRouter()

@router.get("/")
async def root():
    return {"message": "ola"}


@router.post("/message",
    tags=["Message"],
    summary="Post a message",)
async def message_agent(message: Message):
    service = AgentService()
    data = message.__dict__
    response = service.post_message(data)
    return response

