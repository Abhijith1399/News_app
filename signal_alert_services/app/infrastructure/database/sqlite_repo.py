import sqlite3
from app.domain.entities.signal import Signal
from app.domain.repositories.signal_repository import SignalRepository

class SQLiteSignalRepository(SignalRepository):
    def __init__(self, db_path="db/signal.db"):
        self.conn = sqlite3.connect(db_path, check_same_thread=False)
        self._create_table()

    def _create_table(self):
        self.conn.execute("""
        CREATE TABLE IF NOT EXISTS signals (
            id INTEGER PRIMARY KEY,
            event_id INTEGER,
            title TEXT,
            category TEXT,
            signal_type TEXT,
            confidence REAL,
            reason TEXT,
            sentiment TEXT
        )
        """)
        self.conn.commit()

    def add_signal(self, signal: Signal):
        self.conn.execute("""
        INSERT OR REPLACE INTO signals (id, event_id, title, category, signal_type, confidence, reason, sentiment)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (signal.id, signal.event_id, signal.title, signal.category.value,
              signal.signal_type.value, signal.confidence, signal.reason, signal.sentiment.value))
        self.conn.commit()

    def list_signals(self):
        cursor = self.conn.execute("SELECT id, event_id, title, category, signal_type, confidence, reason, sentiment FROM signals")
        signals = []
        for row in cursor:
            from app.domain.entities.signal import Signal
            from app.domain.entities.signal import SignalCategory, SignalType, Sentiment
            signals.append(Signal(
                id=row[0],
                event_id=row[1],
                title=row[2],
                category=SignalCategory(row[3]),
                signal_type=SignalType(row[4]),
                confidence=row[5],
                reason=row[6],
                sentiment=Sentiment(row[7])
            ))
        return signals