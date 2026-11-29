from datetime import datetime
from pydantic import BaseModel


class ReportCreateRequest(BaseModel):
    title: str | None = None


class ReportOut(BaseModel):
    id: int
    user_id: int
    dataset_id: int
    title: str
    report_path: str
    status: str
    created_at: datetime

    model_config = {"from_attributes": True}
