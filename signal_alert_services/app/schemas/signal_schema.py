from pydantic import BaseModel

class SignalResponse(BaseModel):
    id: int
    event_id: int
    title: str
    category: str
    signal_type: str
    confidence: float
    reason: str
    sentiment: str