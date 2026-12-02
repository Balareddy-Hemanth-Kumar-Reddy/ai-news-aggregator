from fastapi import APIRouter, Depends, HTTPException, Query
from app.services.pipeline import run_fetch_and_summarize
from app.services.summarizer import summarize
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


@router.post("/summarize", response_model=schemas.ArticleOut)
def summarize_manual_article(
    article: schemas.ManualArticleCreate,
    db: Session = Depends(get_db),
):
    # Check whether the article already exists
    existing_article = crud.get_article_by_url(db, article.url)

    if existing_article:
        raise HTTPException(
            status_code=409,
            detail="Article with this URL already exists."
        )

    # Prepare article data for database storage
    article_data = schemas.ArticleCreate(
        title=article.title,
        source=article.source,
        url=article.url,
        raw_content=article.content,
    )

    # Save article in PostgreSQL
    db_article = crud.create_article(db, article_data)

    # Generate AI summary
    summary_text = summarize(
        db_article.title,
        db_article.raw_content or ""
    )

    # Save generated summary
    db_article = crud.set_summary(
        db,
        db_article.id,
        summary_text
    )

    return db_article