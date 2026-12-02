from fastapi import FastAPI

from app.database import Base, engine
from app.routers import articles
from app.services.scheduler import start_scheduler

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI News Aggregator",
    description="Fetches news via RSS, summarizes with OpenAI, stores in PostgreSQL.",
    version="1.0.0",
)

app.include_router(articles.router)


@app.on_event("startup")
def on_startup():
    start_scheduler()


@app.get("/")
def root():
    return {
        "status": "ok",
        "docs": "/docs",
        "endpoints": ["/articles", "/articles/{id}", "/articles/fetch"],
    }


@app.get("/health")
def health():
    return {"status": "healthy"}
