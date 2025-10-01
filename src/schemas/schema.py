from pydantic import BaseModel

class Message(BaseModel):
   message: str
   id: str
   name: str