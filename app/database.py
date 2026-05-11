from sqlalchemy import create_engine, engine
from sqlalchemy.orm import sessionmaker, declarative_base

from app.config import settings

async_engine = create_engine(
    settings.database_uri,
    connect_args={"check_same_thread": False},
)


SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    Base.metadata.create_all(bind=engine)