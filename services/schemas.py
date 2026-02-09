from pydantic import BaseModel

class EventOutput(BaseModel):
    response: str
