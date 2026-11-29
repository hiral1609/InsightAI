from datetime import datetime
from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field


class DatasetColumnOut(BaseModel):
    id: int
    column_name: str
    detected_type: str
    detected_role: Optional[str] = None
    missing_count: int
    unique_count: int

    model_config = {"from_attributes": True}


class DatasetOut(BaseModel):
    id: int
    user_id: int
    name: str
    original_filename: str
    file_size: int
    row_count: int
    column_count: int
    status: str
    error_message: Optional[str] = None
    quality_report: Optional[Dict[str, Any]] = None
    is_demo: int
    created_at: datetime
    updated_at: datetime
    columns: List[DatasetColumnOut] = []

    model_config = {"from_attributes": True}


class DatasetUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    column_mappings: Optional[Dict[str, Optional[str]]] = None


class DatasetPreviewOut(BaseModel):
    dataset_id: int
    columns: List[DatasetColumnOut]
    preview_rows: List[Dict[str, Any]]
    quality_report: Dict[str, Any]
