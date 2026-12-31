import logging
from pathlib import Path
from sqlalchemy import create_engine, text
from sqlalchemy.orm import declarative_base, sessionmaker
from app.core.config import get_settings

logger = logging.getLogger(__name__)
settings = get_settings()


def _create_resilient_engine():
    db_url = settings.DATABASE_URL
    if db_url.startswith("postgres://"):
        db_url = db_url.replace("postgres://", "postgresql+psycopg2://", 1)
    elif db_url.startswith("postgresql://") and "+psycopg2" not in db_url:
        db_url = db_url.replace("postgresql://", "postgresql+psycopg2://", 1)

    connect_args = {}
    if db_url.startswith("sqlite"):
        connect_args = {"check_same_thread": False}
    elif db_url.startswith("postgresql"):
        connect_args = {"connect_timeout": 5}

    eng = create_engine(db_url, connect_args=connect_args, pool_pre_ping=True)
    if db_url.startswith("postgresql"):
        try:
            with eng.connect() as conn:
                conn.execute(text("SELECT 1"))
            return eng, "postgresql"
        except Exception as exc:
            logger.warning("PostgreSQL unreachable (%s); falling back to persistent SQLite store.", exc)
            eng.dispose()
            storage_dir = Path(settings.LOCAL_STORAGE_DIR)
            storage_dir.mkdir(parents=True, exist_ok=True)
            fallback_url = f"sqlite:///{(storage_dir / 'insightai_fallback.db').as_posix()}"
            fb_eng = create_engine(
                fallback_url,
                connect_args={"check_same_thread": False},
                pool_pre_ping=True,
            )
            return fb_eng, "sqlite-fallback"

    return eng, "sqlite"


engine, DB_MODE = _create_resilient_engine()
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
