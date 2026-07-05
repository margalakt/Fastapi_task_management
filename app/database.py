import os
from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, declarative_base, sessionmaker

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./task_manager.db") # Database connection string

connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}

engine = create_engine(DATABASE_URL, connect_args=connect_args) # SQLAlchemy engine
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine) # Session factory

Base = declarative_base() # Base model for all models


def get_db() -> Generator[Session, None, None]: # Dependency to get a database session
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
