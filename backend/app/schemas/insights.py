from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field


class InsightsResponse(BaseModel):
    dataset_id: int
    provider: str
    executive_summary: str
    insights: List[Dict[str, Any]]
    recommendations: List[str]
    grounded_metrics: Dict[str, Any]


class ChatRequest(BaseModel):
    question: str = Field(..., min_length=2, max_length=1000)


class ChatResponse(BaseModel):
    dataset_id: int
    question: str
    answer: str
    intent: str
    data_points: Optional[List[Dict[str, Any]]] = None
    chart_type: Optional[str] = None
    chart_title: Optional[str] = None
    metrics_used: Dict[str, Any] = {}
