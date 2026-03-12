import subprocess

services = [
    "uvicorn app.main:app --reload --port 8001 --app-dir auth_service",
    "uvicorn app.main:app --reload --port 8002 --app-dir news_ingestion_service",
    "uvicorn app.main:app --reload --port 8004 --app-dir signal_alert_services"
]

for service in services:
    subprocess.Popen(service, shell=True)

input("All services running. Press Enter to stop...")