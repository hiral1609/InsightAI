from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.api.deps import get_owned_dataset
from app.database.session import get_db
from app.ml.anomaly import detect_anomalies
from app.ml.forecasting import forecast_sales
from app.ml.segmentation import segment_customers
from app.models.dataset import Dataset
from app.schemas.ml import (
    AnomalyRequest,
    AnomalyResponse,
    ForecastRequest,
    ForecastResponse,
    SegmentationRequest,
    SegmentationResponse,
)
from app.utils.helpers import get_role_map, load_dataset_dataframe

router = APIRouter(prefix="/api", tags=["Machine Learning"])


@router.post("/forecast/{dataset_id}", response_model=ForecastResponse)
def run_forecast(
    payload: ForecastRequest = ForecastRequest(),
    dataset: Dataset = Depends(get_owned_dataset),
    db: Session = Depends(get_db),
):
    df = load_dataset_dataframe(dataset)
    role_map = get_role_map(dataset, db)
    try:
        res = forecast_sales(
            df,
            role_map,
            horizon_days=payload.horizon_days,
            model_type=payload.model_type,
        )
        return ForecastResponse(dataset_id=dataset.id, **res)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc))


@router.post("/segmentation/{dataset_id}", response_model=SegmentationResponse)
def run_segmentation(
    payload: SegmentationRequest = SegmentationRequest(),
    dataset: Dataset = Depends(get_owned_dataset),
    db: Session = Depends(get_db),
):
    df = load_dataset_dataframe(dataset)
    role_map = get_role_map(dataset, db)
    try:
        res = segment_customers(df, role_map, n_clusters=payload.n_clusters)
        return SegmentationResponse(dataset_id=dataset.id, **res)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc))


@router.post("/anomalies/{dataset_id}", response_model=AnomalyResponse)
def run_anomaly_detection(
    payload: AnomalyRequest = AnomalyRequest(),
    dataset: Dataset = Depends(get_owned_dataset),
    db: Session = Depends(get_db),
):
    df = load_dataset_dataframe(dataset)
    role_map = get_role_map(dataset, db)
    try:
        res = detect_anomalies(df, role_map, contamination=payload.contamination)
        return AnomalyResponse(dataset_id=dataset.id, **res)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc))
