
from fastapi import FastAPI

app = FastAPI(
    title="Cloud Incident Assistant",
    description="AI-powered assistant for cloud incident investigation",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Cloud Incident Assistant API is running!"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
