from sqlalchemy import event
from sqlmodel import SQLModel, create_engine

from app import models
from app.core.config import DATABASE_URL


def build_engine(url, **kwargs):
    engine = create_engine(url, **kwargs)
    if engine.dialect.name == "sqlite":
        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _):
            connection.execute("PRAGMA foreign_keys=ON")

    return engine


engine = build_engine(DATABASE_URL, pool_pre_ping=True)


def init_db():
    SQLModel.metadata.create_all(engine)
