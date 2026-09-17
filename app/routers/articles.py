from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app import crud, schemas
from app.database import get_db
from app.services.pipeline import run_fetch_and_summarize

router = APIRouter(prefix="/articles", tags=["articles"])


@router.get("/", response_model=list[schemas.ArticleOut])
def read_articles(
    skip: int = 0,
    limit: int = Query(default=20, le=100),
    search: str | None = None,
    db: Session = Depends(get_db),
):
    return crud.list_articles(db, skip=skip, limit=limit, search=search)


@router.get("/{article_id}", response_model=schemas.ArticleOut)
def read_article(article_id: int, db: Session = Depends(get_db)):
    article = crud.get_article(db, article_id)
    if not article:
        raise HTTPException(status_code=404, detail="Article not found")
    return article


@router.post("/fetch", response_model=schemas.FetchResponse)
def trigger_fetch(db: Session = Depends(get_db)):
    """Manually trigger an immediate fetch + summarize cycle."""
    return run_fetch_and_summarize(db)
