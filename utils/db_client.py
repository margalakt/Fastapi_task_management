from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.database import Base

DATABASE_URL = "sqlite:///./task_manager.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
)

SessionLocal = sessionmaker(bind=engine)


def create_tables():
    Base.metadata.create_all(bind=engine)


def create_session():
    return SessionLocal()
