import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL", "postgresql://postgres:postgres@localhost:15432/ai_news_db"
    )
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

    # Comma-separated list of RSS feed URLs to pull articles from
    RSS_FEEDS: list[str] = os.getenv(
        "RSS_FEEDS",
        "https://feeds.bbci.co.uk/news/technology/rss.xml,"
        "https://techcrunch.com/feed/",
    ).split(",")

    # How often (in hours) the background scheduler fetches new articles
    FETCH_INTERVAL_HOURS: int = int(os.getenv("FETCH_INTERVAL_HOURS", "3"))


settings = Settings()
