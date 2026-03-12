from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.auth_routes import router as auth_router

from app.infrastructure.database.sqlite import engine, Base

app = FastAPI()

# Create tables automatically
@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)

# CORS settings
origins = ["http://localhost:5173", "http://127.0.0.1:5173"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
