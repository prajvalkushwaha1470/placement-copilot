from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app.core.config import get_settings

settings = get_settings()

connect_args = {}
if settings.database_url.startswith("sqlite"):
    connect_args = {"check_same_thread": False}

engine = create_engine(
    settings.database_url,
    connect_args=connect_args,
    pool_pre_ping=True,
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db() -> None:
    # Import models so metadata is registered before create_all
    from app.models import (  # noqa: F401
        course,
        exercise,
        interview,
        learning_message,
        learning_session,
        lesson,
        lesson_progress,
        progress,
        resume,
        study_plan,
        user,
    )

    Base.metadata.create_all(bind=engine)

    from app.utils.learn_hub_seed import seed_learn_hub

    db = SessionLocal()
    try:
        seed_learn_hub(db)
    finally:
        db.close()
