from fastapi import FastAPI
from app.routers import health
from app.core.config import settings
from app.routers.auth import router as auth_router
from app.routers.users import router as users_router
from app.routers.plans import router as plans_router
from app.routers.subscriptions import router as subscription_router

app = FastAPI(
    title=settings.APP_NAME,
    description="API for managing Subscriptions , payments and invoices.",
    version=settings.APP_VERSION,
    debug=settings.DEBUG
)

app.include_router(health.router,
                   prefix=settings.API_V1_PREFIX)

app.include_router(auth_router,prefix=settings.API_V1_PREFIX)

app.include_router(users_router,prefix=settings.API_V1_PREFIX)

app.include_router(plans_router,prefix=settings.API_V1_PREFIX)

app.include_router(subscription_router,prefix=settings.API_V1_PREFIX)

@app.get("/")
def root():
    return {"message": "Billing api is running successfully"}