from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import analytics, auth, datasets, insights, ml, reports
from app.core.config import get_settings
from app.core.logging import configure_logging
from app.core.rate_limit import RateLimitMiddleware
from app.database.base import Base
from app.database.session import DB_MODE, engine

settings = get_settings()
configure_logging(settings.DEBUG)


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        Base.metadata.create_all(bind=engine)
    except Exception as exc:
        import logging
        logging.getLogger(__name__).error("Database init failed during startup: %s", exc)
    yield


app = FastAPI(
    title="InsightAI ? AI-Powered Business Intelligence API",
    description="REST API for dataset ingestion, automated cleaning, analytics, ML forecasting, RFM segmentation, anomaly detection, AI insights, Ask InsightAI chat, and PDF reporting.",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_origin_regex=r"https://.*\.vercel\.app",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.add_middleware(RateLimitMiddleware, max_requests_per_minute=settings.RATE_LIMIT_PER_MINUTE)

app.include_router(auth.router)
app.include_router(datasets.router)
app.include_router(analytics.router)
app.include_router(ml.router)
app.include_router(insights.router)
app.include_router(reports.router)


@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "healthy", "app": settings.APP_NAME, "environment": settings.ENVIRONMENT, "database": DB_MODE}
