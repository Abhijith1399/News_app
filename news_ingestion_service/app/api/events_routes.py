from fastapi import APIRouter

from app.infrastructure.database.sqlite_repo import SQLiteEventRepository
from app.infrastructure.external.newsapi_client import NewsAPIClient
from app.infrastructure.nlp.gliner_engine import GLiNEREngine

from app.domain.usecases.fetch_news import FetchNewsUseCase
from app.domain.usecases.extract_events import ExtractEventsUseCase
from app.domain.usecases.normalize_events import NormalizeEventsUseCase

router = APIRouter()

# ---------------- CORE INGEST FUNCTION ---------------- #

def run_ingestion():
    repository = SQLiteEventRepository()
    news_client = NewsAPIClient()
    nlp_engine = GLiNEREngine()

    fetch_usecase = FetchNewsUseCase(news_client)
    extract_usecase = ExtractEventsUseCase(nlp_engine)
    normalize_usecase = NormalizeEventsUseCase(repository)

    articles = fetch_usecase.execute()
    events = extract_usecase.execute(articles)
    normalize_usecase.execute(events)

    return {"message": "News ingested successfully"}


# ---------------- ROUTES ---------------- #

@router.post("/ingest")
def ingest_news():
    try:
        return run_ingestion()
    except Exception as e:
        return {"error": str(e)}


@router.get("/events")
def get_events():
    repository = SQLiteEventRepository()
    return repository.get_all_events()
