from fastapi import FastAPI
from app.config import settings
from app.routers import estimations

app = FastAPI(
    title="Estimador CAG API",
    description="API de estimación de proyectos de software mediante Cache-Augmented Generation (CAG).",
    version="0.1.0",
)

app.include_router(estimations.router, prefix="/api/v1")


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "environment": settings.APP_ENV,
        "provider": settings.LLM_PROVIDER,
        "model": settings.LLM_MODEL,
    }

@app.get("/")
def root():
    return {
        "app": "Estimador CAG API",
        "version": "0.1.0",
        "docs": "/docs"
    }



