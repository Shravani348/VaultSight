
from fastapi import FastAPI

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
