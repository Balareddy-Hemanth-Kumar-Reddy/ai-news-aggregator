from sqlalchemy import Column, Integer, String, Text, DateTime, func

from app.database import Base


class Article(Base):
    __tablename__ = "articles"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(500), nullable=False)
    source = Column(String(200))
    url = Column(String(1000), unique=True, nullable=False, index=True)
    published_at = Column(DateTime, nullable=True)
    raw_content = Column(Text)
    summary = Column(Text)
    created_at = Column(DateTime, server_default=func.now())
