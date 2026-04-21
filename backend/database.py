from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Kết nối tới Postgres (localhost vì bạn đang chạy script từ máy host)
SQLALCHEMY_DATABASE_URL = "postgresql://admin:secure_password@localhost:5432/viral_db"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()
