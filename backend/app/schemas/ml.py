from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field


class ForecastRequest(BaseModel):
    horizon_days: int = Field(default=30, ge=7, le=90)
    model_type: str = Field(default="xgboost")  # moving_average, linear_regression, random_forest, xgboost


class ForecastResponse(BaseModel):
    dataset_id: int
    horizon_days: int
    model_type: str
    model_metrics: Dict[str, Any]
    historical: List[Dict[str, Any]]
    forecast: List[Dict[str, Any]]
    summary: Dict[str, Any]
    disclaimer: str


class SegmentationRequest(BaseModel):
    n_clusters: Optional[int] = Field(default=None, ge=2, le=6)


class SegmentationResponse(BaseModel):
    dataset_id: int
    total_customers: int
    segments: List[Dict[str, Any]]
    customer_points: List[Dict[str, Any]]
    insights: List[str]


class AnomalyRequest(BaseModel):
    contamination: float = Field(default=0.05, ge=0.01, le=0.25)


class AnomalyResponse(BaseModel):
    dataset_id: int
    method_used: str
    total_anomalies: int
    anomalies: List[Dict[str, Any]]
    timeline: List[Dict[str, Any]]
