from apscheduler.schedulers.background import BackgroundScheduler

from app.config import settings
from app.database import SessionLocal
from app.services.pipeline import run_fetch_and_summarize

scheduler = BackgroundScheduler()


def scheduled_job():
    db = SessionLocal()
    try:
        result = run_fetch_and_summarize(db)
        print(f"[scheduler] fetch run complete: {result}")
    finally:
        db.close()


def start_scheduler():
    if scheduler.running:
        return
    scheduler.add_job(
        scheduled_job,
        "interval",
        hours=settings.FETCH_INTERVAL_HOURS,
        id="fetch_articles_job",
        replace_existing=True,
    )
    scheduler.start()
