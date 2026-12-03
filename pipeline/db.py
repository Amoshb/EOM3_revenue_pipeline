"""The database connection: PostgreSQL from .env, or a local fallback if it can't be reached."""
from __future__ import annotations

import os

from sqlalchemy import URL, create_engine, text
from sqlalchemy.engine import Engine

from pipeline.settings import FALLBACK_DB


def get_postgres_engine() -> Engine:
    """A SQLAlchemy engine for the PostgreSQL database named in .env."""
    return create_engine(URL.create(
        "postgresql+psycopg",
        username=os.environ["PGUSER"],
        password=os.environ["PGPASSWORD"],
        host=os.environ["PGHOST"],
        port=int(os.environ["PGPORT"]),
        database=os.environ["PGDATABASE"],
    ))


def get_engine() -> Engine:
    """PostgreSQL if it answers; otherwise a local SQLite file, so you can keep working."""
    try:
        engine = get_postgres_engine()
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        print("Connected to PostgreSQL.")
        return engine
    except Exception as error:                 # no .env, wrong password, or the server is down
        print("PostgreSQL is not available, so the pipeline is using the offline fallback.")
        print("  Reason:", type(error).__name__)
        FALLBACK_DB.parent.mkdir(parents=True, exist_ok=True)
        return create_engine(f"sqlite:///{FALLBACK_DB}")


def is_postgres(engine: Engine) -> bool:
    """True for the cohort PostgreSQL database, False for the offline fallback."""
    return engine.dialect.name == "postgresql"
