from fastapi import APIRouter
from app.domain.usecases.generate_signal import generate_signal, intelligence_summary
from app.infrastructure.database.sqlite_repo import SQLiteSignalRepository
from app.schemas.signal_schema import SignalResponse
import requests

router = APIRouter()
repo = SQLiteSignalRepository()
MS1_URL = "http://127.0.0.1:8002/events"

@router.get("/", response_model=list[SignalResponse])
def fetch_and_process_signals():
    events = requests.get(MS1_URL).json()
    processed_signals = []

    for event in events:
        signal = generate_signal(event)
        repo.add_signal(signal)
        processed_signals.append(signal)

    return processed_signals