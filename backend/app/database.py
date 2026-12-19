from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL, make_url

from app.config import Settings


def database_url(settings: Settings) -> URL:
    if not settings.database_url:
        raise ValueError("DATABASE_URL is required for database connectivity.")
    url = make_url(settings.database_url)
    if url.drivername not in {"postgresql", "postgresql+psycopg"}:
        raise ValueError("DATABASE_URL must use PostgreSQL with psycopg.")
    return url.set(drivername="postgresql+psycopg")


def check_database(settings: Settings) -> None:
    engine = create_engine(
        database_url(settings),
        pool_pre_ping=True,
        connect_args={"connect_timeout": 5},
    )
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1")).scalar_one()
    finally:
        engine.dispose()
