from datetime import datetime, timezone
from sqlalchemy import Column, DateTime, ForeignKey, Index, Integer, JSON, String, Text
from sqlalchemy.orm import relationship
from app.database.session import Base


class Dataset(Base):
    __tablename__ = "datasets"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(255), nullable=False)
    original_filename = Column(String(255), nullable=False)
    file_path = Column(String(512), nullable=False)
    cleaned_file_path = Column(String(512), nullable=True)
    file_size = Column(Integer, nullable=False, default=0)
    row_count = Column(Integer, nullable=False, default=0)
    column_count = Column(Integer, nullable=False, default=0)
    status = Column(String(32), default="Uploaded", nullable=False, index=True)
    error_message = Column(Text, nullable=True)
    quality_report = Column(JSON, nullable=True)
    is_demo = Column(Integer, default=0, nullable=False)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)
    updated_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    owner = relationship("User", back_populates="datasets")
    columns = relationship("DatasetColumn", back_populates="dataset", cascade="all, delete-orphan")
    analytics_results = relationship("AnalyticsResult", back_populates="dataset", cascade="all, delete-orphan")
    reports = relationship("Report", back_populates="dataset", cascade="all, delete-orphan")


class DatasetColumn(Base):
    __tablename__ = "dataset_columns"

    id = Column(Integer, primary_key=True, index=True)
    dataset_id = Column(Integer, ForeignKey("datasets.id", ondelete="CASCADE"), nullable=False, index=True)
    column_name = Column(String(255), nullable=False)
    detected_type = Column(String(64), nullable=False)  # numerical, categorical, datetime, text
    detected_role = Column(String(64), nullable=True)   # revenue, date, customer, product, quantity, profit, category, region, order_id
    missing_count = Column(Integer, default=0, nullable=False)
    unique_count = Column(Integer, default=0, nullable=False)

    dataset = relationship("Dataset", back_populates="columns")

    __table_args__ = (Index("ix_dataset_columns_dataset_role", "dataset_id", "detected_role"),)
