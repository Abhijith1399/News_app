from dataclasses import dataclass
from enum import Enum

class AlertStatus(str, Enum):
    PENDING = "Pending"
    SENT = "Sent"
    FAILED = "Failed"

@dataclass
class Alert:
    id: int
    signal_id: int
    recipient_email: str
    status: AlertStatus