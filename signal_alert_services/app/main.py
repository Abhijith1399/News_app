from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.signals_routes import router as signals_router

app = FastAPI(title="Signal Alert Service MS2")

# =================== CORS SETTINGS ===================
origins = [
    "http://localhost:5173",  # React frontend URL
    "http://127.0.0.1:5173",  # Optional: if using 127.0.0.1
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,           # Allow these origins
    allow_credentials=True,          # Allow cookies/auth
    allow_methods=["*"],             # Allow all HTTP methods
    allow_headers=["*"],             # Allow all headers
)
# =====================================================

# Include your signals router
app.include_router(signals_router, prefix="/signals", tags=["Signals"])