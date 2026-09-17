from sqlalchemy.orm import Session
from sqlalchemy import or_

from app import models, schemas


def get_article(db: Session, article_id: int) -> models.Article | None:
    return db.query(models.Article).filter(models.Article.id == article_id).first()


def get_article_by_url(db: Session, url: str) -> models.Article | None:
    return db.query(models.Article).filter(models.Article.url == url).first()


def list_articles(
    db: Session, skip: int = 0, limit: int = 20, search: str | None = None
) -> list[models.Article]:
    query = db.query(models.Article)
    if search:
        like = f"%{search}%"
        query = query.filter(
            or_(models.Article.title.ilike(like), models.Article.summary.ilike(like))
        )
    return (
        query.order_by(models.Article.published_at.desc().nullslast())
        .offset(skip)
        .limit(limit)
        .all()
    )


def create_article(db: Session, article: schemas.ArticleCreate) -> models.Article:
    db_article = models.Article(**article.model_dump())
    db.add(db_article)
    db.commit()
    db.refresh(db_article)
    return db_article


def set_summary(db: Session, article_id: int, summary: str) -> models.Article | None:
    db_article = get_article(db, article_id)
    if db_article:
        db_article.summary = summary
        db.commit()
        db.refresh(db_article)
    return db_article
