from datetime import datetime
from pydantic import BaseModel, ConfigDict


class ArticleBase(BaseModel):
    title: str
    source: str | None = None
    url: str
    published_at: datetime | None = None


class ArticleCreate(ArticleBase):
    raw_content: str | None = None


class ArticleOut(ArticleBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    summary: str | None = None
    created_at: datetime


class FetchResponse(BaseModel):
    fetched: int
    summarized: int
    skipped_duplicates: int


class ManualArticleCreate(BaseModel):
    title: str
    content: str
    url: str
    source: str | None = "Manual"