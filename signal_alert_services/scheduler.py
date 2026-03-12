import threading
import time
import requests
from app.domain.usecases.generate_signal import generate_signal, intelligence_summary
from app.infrastructure.database.sqlite_repo import SQLiteSignalRepository

repo = SQLiteSignalRepository()
MS1_URL = "http://127.0.0.1:8002/events"

def poll_ms1():
    while True:
        try:
            events = requests.get(MS1_URL).json()
            for event in events:
                signal = generate_signal(event)
                repo.add_signal(signal)
                print(intelligence_summary(signal))
            time.sleep(60)
        except Exception as e:
            print("Polling error:", e)
            time.sleep(60)

threading.Thread(target=poll_ms1, daemon=True).start()