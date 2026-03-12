from fastapi import APIRouter
from app.infrastructure.database.sqlite_repo import SQLiteSignalRepository
from app.domain.usecases.send_alert import send_alert
from app.domain.entities.alert import Alert, AlertStatus

router = APIRouter()
repo = SQLiteSignalRepository()

# Default recipient for demo
DEFAULT_RECIPIENT = "recipient@example.com"

@router.post("/send/{signal_id}")
def send_signal_alert(signal_id: int):
    """Send an email alert for a specific signal by ID."""
    signals = repo.list_signals()
    signal = next((s for s in signals if s.id == signal_id), None)
    if not signal:
        return {"error": "Signal not found"}

    alert = Alert(
        id=signal_id,
        signal_id=signal.id,
        recipient_email=DEFAULT_RECIPIENT,
        status=AlertStatus.PENDING
    )

    summary = f"{signal.title} | Category: {signal.category.value} | Type: {signal.signal_type.value} | Confidence: {signal.confidence}"

    sent_alert = send_alert(alert, summary)

    return {
        "signal_id": signal_id,
        "alert_status": sent_alert.status.value,
        "recipient": sent_alert.recipient_email,
        "summary": summary
    }
    