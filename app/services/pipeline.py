from sqlalchemy.orm import Session

from app import crud, schemas
from app.services.fetcher import fetch_raw_articles
from app.services.summarizer import summarize


def run_fetch_and_summarize(db: Session) -> dict:
    raw_articles = fetch_raw_articles()

    fetched = 0
    summarized = 0
    skipped = 0

    for raw in raw_articles:
        if not raw.get("url"):
            continue

        if crud.get_article_by_url(db, raw["url"]):
            skipped += 1
            continue

        article_in = schemas.ArticleCreate(
            title=raw["title"],
            source=raw["source"],
            url=raw["url"],
            published_at=raw["published_at"],
            raw_content=raw["raw_content"],
        )
        db_article = crud.create_article(db, article_in)
        fetched += 1

        summary_text = summarize(db_article.title, db_article.raw_content or "")
        crud.set_summary(db, db_article.id, summary_text)
        summarized += 1

    return {
        "fetched": fetched,
        "summarized": summarized,
        "skipped_duplicates": skipped,
    }
