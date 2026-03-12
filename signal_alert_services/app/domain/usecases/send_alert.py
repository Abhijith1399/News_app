from app.domain.entities.alert import Alert, AlertStatus
from app.infrastructure.email.smtp_client import send_email

def send_alert(alert: Alert, message: str):
    try:
        send_email(alert.recipient_email, "New Signal Alert", message)
        alert.status = AlertStatus.SENT
    except Exception:
        alert.status = AlertStatus.FAILED
    return alert