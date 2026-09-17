from app.services.fetcher import fetch_raw_articles


def test_fetch_raw_articles_returns_list():
    """Smoke test: hits real RSS feeds, just checks shape of the result.

    Requires network access. In CI you'd normally mock feedparser.parse
    instead of hitting the network — left simple here for a first pass.
    """
    articles = fetch_raw_articles()
    assert isinstance(articles, list)
    if articles:
        first = articles[0]
        assert "title" in first
        assert "url" in first
