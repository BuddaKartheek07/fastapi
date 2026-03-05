import os

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# load database URL from environment, fall back to hardcoded value
# you can export DATABASE_URL or set it in your environment
# example: postgresql://postgres:password@localhost:5432/kartheek
db_url = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:10071007@localhost:5432/kartheek",
)

engine = create_engine(db_url)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
 