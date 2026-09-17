from datetime import datetime, timezone

import feedparser
from feedparser.util import FeedParserDict

from app.config import settings


def _parse_date(entry: FeedParserDict) -> datetime | None:
    if getattr(entry, "published_parsed", None):
        return datetime(*entry.published_parsed[:6], tzinfo=timezone.utc)
    return None


def fetch_raw_articles() -> list[dict]:
    """Pull entries from all configured RSS feeds.

    Returns a list of plain dicts (title, url, source, published_at,
    raw_content) — no DB or OpenAI calls happen here, keeping this
    function easy to unit test in isolation.
    """
    articles: list[dict] = []

    for feed_url in settings.RSS_FEEDS:
        feed_url = feed_url.strip()
        if not feed_url:
            continue

        parsed = feedparser.parse(feed_url)
        source_name = parsed.feed.get("title", feed_url)

        for entry in parsed.entries:
            content = entry.get("summary", "") or entry.get("description", "")
            articles.append(
                {
                    "title": entry.get("title", "Untitled"),
                    "url": entry.get("link"),
                    "source": source_name,
                    "published_at": _parse_date(entry),
                    "raw_content": content,
                }
            )

    return articles
