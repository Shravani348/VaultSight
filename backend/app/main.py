from fastapi import FastAPI, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.database.connection import get_db

app = FastAPI(
    title="VaultSight API",
    description="Automated Insider Threat Detection and Behavioral Risk Analytics System",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to VaultSight API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.get("/health/database")
def database_health(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))

    return {
        "status": "healthy",
        "database": "connected"
    }