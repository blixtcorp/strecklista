from sqlmodel import SQLModel, create_engine, Session
from sqlalchemy.pool import StaticPool
from utils.config import settings
from sqlmodel import create_engine

sqlite_file_name = "vending.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

# connect_args={"check_same_thread": False} is required for SQLite + FastAPI
engine = create_engine(settings.DATABASE_URL, connect_args={"check_same_thread": False})

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session