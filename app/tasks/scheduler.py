from apscheduler.schedulers.background import BackgroundScheduler
from app.database.sessions import SessionLocal
from app.services.subscription import expire_subscriptions

scheduler = BackgroundScheduler()

def run_expiry_job():
    db=SessionLocal()
    try:
        result = expire_subscriptions(db)
        print(result)

    except Exception as e:
        print(f"Subscription expiry job failed: {e}")

    finally:
        db.close()

scheduler.add_job(
    run_expiry_job,
    trigger="interval",
    seconds = 20,
    id = "subscription expiry job",
    replace_existing=True
)