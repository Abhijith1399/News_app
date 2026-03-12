from enum import Enum
from dataclasses import dataclass

class SignalCategory(str, Enum):
    STRATEGIC_ACTIVITY = "Strategic Activity"
    OPERATIONAL_ACTIVITY = "Operational Activity"
    THREAT = "Threat"

class SignalType(str, Enum):
    OPERATIONAL = "Operational Signal"
    ALERT = "Alert Signal"
    WARNING = "Warning Signal"

class Sentiment(str, Enum):
    POSITIVE = "Positive"
    NEUTRAL = "Neutral"
    NEGATIVE = "Negative"

@dataclass
class Signal:
    id: int
    event_id: int
    title: str
    category: SignalCategory
    signal_type: SignalType
    confidence: float
    reason: str
    sentiment: Sentiment