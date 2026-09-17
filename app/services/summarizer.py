from openai import OpenAI

from app.config import settings

_client: OpenAI | None = None


def _get_client() -> OpenAI:
    global _client
    if _client is None:
        _client = OpenAI(api_key=settings.OPENAI_API_KEY)
    return _client

SYSTEM_PROMPT = (
    "You summarize news articles in 2-3 concise, neutral sentences. "
    "Do not add opinions or information not present in the text."
)


def summarize(title: str, raw_content: str) -> str:
    """Call OpenAI to produce a short summary of an article.

    Falls back to a truncated version of the raw content if the API
    call fails, so a single bad request never breaks the fetch job.
    """
    if not raw_content.strip():
        return "No content available to summarize."

    if not settings.OPENAI_API_KEY:
        return raw_content[:300].strip() + "..."

    try:
        response = _get_client().chat.completions.create(
            model=settings.OPENAI_MODEL,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {
                    "role": "user",
                    "content": f"Title: {title}\n\nContent: {raw_content[:4000]}",
                },
            ],
            temperature=0.3,
            max_tokens=150,
        )
        return response.choices[0].message.content.strip()
    except Exception as exc:  # noqa: BLE001 - log and degrade gracefully
        print(f"[summarizer] OpenAI call failed: {exc}")
        return raw_content[:300].strip() + "..."
