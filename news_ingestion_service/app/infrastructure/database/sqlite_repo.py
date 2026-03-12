from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker
from app.domain.repositories.event_repository import EventRepository
from dotenv import load_dotenv
import os

load_dotenv()
#DATABASE_URL = "sqlite:///./news_ingestion_service/db/events.db"
DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()


class EventModel(Base):
    __tablename__ = "events"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, unique=True)
    description = Column(String)
    location = Column(String)
    date = Column(String)
    source = Column(String)


Base.metadata.create_all(bind=engine)


class SQLiteEventRepository(EventRepository):

    def save_event(self, event):
        db = SessionLocal()
        db_event = EventModel(
            title=event.title,
            description=event.description,
            location=event.location,
            date=event.date,
            source=event.source,
        )
        db.add(db_event)
        db.commit()
        db.close()

    def get_all_events(self):
        db = SessionLocal()
        events = db.query(EventModel).all()
        db.close()
        return events

    def exists_by_title(self, title):
        db = SessionLocal()
        event = db.query(EventModel).filter_by(title=title).first()
        db.close()
        return event is not None
