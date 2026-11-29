from typing import Any, Dict, List, Optional
from pydantic import BaseModel


class KPIItem(BaseModel):
    label: str
    value: float
    formatted_value: str
    change_percent: Optional[float] = None
    trend: str = "neutral"  # up, down, neutral


class AnalyticsOverviewOut(BaseModel):
    dataset_id: int
    kpis: Dict[str, KPIItem]
    date_range: Dict[str, Optional[str]]
    filters: Dict[str, List[str]]
    revenue_over_time: List[Dict[str, Any]]
    sales_by_product: List[Dict[str, Any]]
    sales_by_category: List[Dict[str, Any]]
    sales_by_region: List[Dict[str, Any]]
    customer_growth: List[Dict[str, Any]]
    profit_margin_avg: float
    total_quantity_sold: float
    summary_stats: Dict[str, Any]
