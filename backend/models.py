import uuid

from sqlalchemy import (
    JSON,
    Boolean,
    Column,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
)
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.sql import func


class Base(DeclarativeBase):  # type: ignore
    pass


# --- NHÓM 1: QUẢN TRỊ & NGƯỜI DÙNG ---
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, server_default=func.now())


# --- NHÓM 2: ĐIỀU PHỐI CÔNG VIỆC (ORCHESTRATION) ---
class Job(Base):
    __tablename__ = "jobs"
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(Integer, ForeignKey("users.id"))
    type = Column(String)  # 'analysis', 'generation', 'trend_crawl'
    status = Column(String, default="pending")  # pending, running, completed, failed
    payload = Column(JSON)  # Thông số đầu vào
    result = Column(JSON, nullable=True)  # Kết quả đầu ra
    created_at = Column(DateTime, server_default=func.now())


# --- NHÓM 3: DỮ LIỆU THÔ & ETL (LỚP 5) ---
class PlatformContent(Base):
    __tablename__ = "platform_contents"
    id = Column(Integer, primary_key=True)
    platform = Column(String, index=True)  # tiktok, youtube, reels
    external_id = Column(String, unique=True, index=True)
    raw_data = Column(JSON)  # Dữ liệu JSON gốc từ API
    is_processed = Column(Boolean, default=False)
    created_at = Column(DateTime, server_default=func.now())


class ETLRun(Base):
    __tablename__ = "etl_runs"
    id = Column(Integer, primary_key=True)
    task_name = Column(String)
    status = Column(String)
    records_processed = Column(Integer, default=0)
    started_at = Column(DateTime, server_default=func.now())
    finished_at = Column(DateTime, nullable=True)


# --- NHÓM 4: AI ANALYSIS & TRENDS (LỚP 3-4) ---
class ViralItem(Base):
    __tablename__ = "viral_items"
    id = Column(Integer, primary_key=True)
    content_id = Column(Integer, ForeignKey("platform_contents.id"))
    viral_score = Column(Float)
    ai_analysis = Column(JSON)  # Hook, Storyline, Why it's viral
    created_at = Column(DateTime, server_default=func.now())


class TrendSnapshot(Base):
    __tablename__ = "trend_snapshots"
    id = Column(Integer, primary_key=True)
    topic = Column(String, index=True)
    growth_rate = Column(Float)
    metadata_json = Column(JSON)
    captured_at = Column(DateTime, server_default=func.now())


class HashtagMetadata(Base):
    __tablename__ = "hashtag_metadata"
    id = Column(Integer, primary_key=True)
    tag = Column(String, unique=True, index=True)
    view_count = Column(String)  # Dùng string cho số lớn hoặc BigInt
    trend_category = Column(String)


# --- NHÓM 5: OUTPUT & BÁO CÁO ---
class VideoProfile(Base):
    __tablename__ = "video_profiles"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    title = Column(String)
    script = Column(Text)
    optimized_tags = Column(JSON)


class Report(Base):
    __tablename__ = "reports"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    summary = Column(Text)
    data_points = Column(JSON)
    created_at = Column(DateTime, server_default=func.now())
