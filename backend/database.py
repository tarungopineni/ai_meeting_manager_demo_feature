from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import make_url
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
import os
load_dotenv()

SQLALCHEMY_DATABASE_URL = os.getenv("POSTGRES_URL")

database_url = make_url(SQLALCHEMY_DATABASE_URL)
engine_options = {}
if database_url.get_driver_name() == "psycopg2" and database_url.get_backend_name() == "postgresql":
    engine_options = {
        "pool_size": 3,
        "max_overflow": 2,
        "pool_timeout": 10,
        "pool_pre_ping": True,
        "connect_args": {"connect_timeout": 5},
    }

engine = create_engine(database_url, **engine_options)
SessionLocal = sessionmaker(autoflush=False,autocommit=False,bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()