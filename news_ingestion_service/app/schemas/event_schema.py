from pydantic import BaseModel

class EventResponse(BaseModel):
    id: int
    title: str
    description: str
    location: str
    date: str
    source: str

    class Config:
        orm_mode = True
