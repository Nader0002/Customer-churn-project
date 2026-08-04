# Configure the PostgreSQL database connection

import os

from dotenv import load_dotenv

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


# Load environment variables from the .env file

load_dotenv()


# Read database configuration

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")


# Build the database connection URL

DATABASE_URL = (
    f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}"
    f"@/{DB_NAME}"
    f"?host={DB_HOST}"
)


# Create the database engine

engine = create_engine(DATABASE_URL)


# Create database sessions

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# Create the base class for database models

Base = declarative_base()