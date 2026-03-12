from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from apscheduler.schedulers.background import BackgroundScheduler
from app.api.events_routes import router

app = FastAPI(title="News Ingestion Service")

# ---------------- CORS FIX ---------------- #

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # 🔥 allow all for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include router
app.include_router(router)

# ---------------- SCHEDULER ---------------- #

scheduler = BackgroundScheduler()

def auto_ingest_job():
    from app.api.events_routes import run_ingestion
    run_ingestion()
    print("Auto ingestion completed")

@app.on_event("startup")
def start_scheduler():
    scheduler.add_job(auto_ingest_job, "interval", minutes=10)
    scheduler.start()
    print("Scheduler started")

@app.on_event("shutdown")
def shutdown_scheduler():
    scheduler.shutdown()
