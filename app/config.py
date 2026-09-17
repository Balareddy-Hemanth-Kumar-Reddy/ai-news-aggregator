import os
from dotenv import load_dotenv

load_dotenv()


def _get_fetch_interval_hours() -> int:
    try:
        value = int(os.getenv("FETCH_INTERVAL_HOURS", "3"))
    except (TypeError, ValueError):
        return 3
    return value if value > 0 else 3


class Settings:
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL", "postgresql://postgres:postgres@db:5432/news_db"
    )
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

    # Comma-separated list of RSS feed URLs to pull articles from
    RSS_FEEDS: list[str] = [
        url.strip()
        for url in os.getenv(
            "RSS_FEEDS",
            "https://feeds.bbci.co.uk/news/technology/rss.xml,"
            "https://techcrunch.com/feed/",
        ).split(",")
        if url.strip()
    ]

    # How often (in hours) the background scheduler fetches new articles
    FETCH_INTERVAL_HOURS: int = _get_fetch_interval_hours()


settings = Settings()

# Don't crash at import time when the key is missing (tests, local dev
# without OpenAI access). The summarizer degrades gracefully and returns
# truncated raw content when the API key is absent or the call fails.
