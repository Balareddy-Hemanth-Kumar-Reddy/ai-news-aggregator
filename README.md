# AI News Aggregator & Summarizer

An end-to-end GenAI project that pulls articles from RSS feeds, summarizes
them with OpenAI, stores everything in PostgreSQL, and serves it through a
FastAPI REST API. Runs locally with Docker Compose and deploys to Render.

## Stack
- **Python 3.12 / FastAPI** — REST API
- **PostgreSQL** — storage
- **OpenAI API** — summarization
- **APScheduler** — periodic background fetching
- **Docker / Docker Compose** — local dev and deployment

## Architecture
```
RSS Feeds --> fetcher.py --> pipeline.py --> summarizer.py (OpenAI)
                                  |
                                  v
                            PostgreSQL (articles table)
                                  |
                                  v
                          FastAPI routes (/articles)
```
A background scheduler runs the fetch-and-summarize pipeline every
`FETCH_INTERVAL_HOURS`; the same pipeline is also triggerable manually via
`POST /articles/fetch`.

## Local setup
1. Clone the repo and `cd` into it.
2. Copy env file: `cp .env.example .env` and add your `OPENAI_API_KEY`.
3. Run: `docker compose up --build`
4. API is live at `http://localhost:8000` — interactive docs at
   `http://localhost:8000/docs`.
5. Trigger a fetch: `curl -X POST http://localhost:8000/articles/fetch`
6. List articles: `curl http://localhost:8000/articles`

## Running without Docker
```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
# Point DATABASE_URL in .env at a local Postgres instance
uvicorn app.main:app --reload
```

## API endpoints
| Method | Path                    | Description                          |
|--------|-------------------------|---------------------------------------|
| GET    | `/articles`             | List articles (supports `?search=`)  |
| GET    | `/articles/{id}`        | Get a single article                 |
| POST   | `/articles/fetch`       | Manually trigger fetch + summarize   |
| GET    | `/health`               | Health check                         |

## Deploying to Render
1. Push this repo to GitHub.
2. On Render: **New > PostgreSQL** — create a free Postgres instance, copy
   its internal connection string.
3. On Render: **New > Web Service** — connect the GitHub repo.
   - Environment: Docker
   - Add environment variables: `DATABASE_URL` (from step 2),
     `OPENAI_API_KEY`, `OPENAI_MODEL`, `RSS_FEEDS`, `FETCH_INTERVAL_HOURS`
4. Deploy. Render builds the Dockerfile and exposes the service on a public
   URL — visit `/docs` there to confirm it's live.

## Tests
```bash
pytest
```

## Possible extensions
- Add categorization/tagging via OpenAI (topic classification)
- Add a `/articles/{id}/similar` endpoint using embeddings
- Swap manual scheduling for Celery + Redis if scaling up
- Add authentication for the fetch-trigger endpoint before public deployment
