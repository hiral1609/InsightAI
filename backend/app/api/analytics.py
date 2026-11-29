from typing import Optional
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.analytics.engine import AnalyticsEngine
from app.api.deps import get_owned_dataset
from app.database.session import get_db
from app.models.dataset import Dataset
from app.schemas.analytics import AnalyticsOverviewOut
from app.utils.helpers import get_role_map, load_dataset_dataframe

router = APIRouter(prefix="/api/analytics", tags=["Analytics"])


def _get_filtered_engine(
    dataset: Dataset,
    db: Session,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    category: Optional[str] = None,
    region: Optional[str] = None,
) -> AnalyticsEngine:
    df = load_dataset_dataframe(dataset)
    role_map = get_role_map(dataset, db)
    engine = AnalyticsEngine(df, role_map)
    if any([start_date, end_date, category, region]):
        return engine.apply_filters(start_date=start_date, end_date=end_date, category=category, region=region)
    return engine


@router.get("/{dataset_id}/overview", response_model=AnalyticsOverviewOut)
def get_overview(
    start_date: Optional[str] = Query(None),
    end_date: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    region: Optional[str] = Query(None),
    dataset: Dataset = Depends(get_owned_dataset),
    db: Session = Depends(get_db),
):
    df = load_dataset_dataframe(dataset)
    role_map = get_role_map(dataset, db)
    base_engine = AnalyticsEngine(df, role_map)
    filters = base_engine.available_filters()
    filtered = base_engine.apply_filters(start_date=start_date, end_date=end_date, category=category, region=region)
    overview = filtered.compute_overview()
    overview["filters"] = filters
    return {"dataset_id": dataset.id, **overview}


@router.get("/{dataset_id}/revenue")
def get_revenue_trends(
    granularity: str = Query("daily", pattern="^(daily|monthly|yearly)$"),
    start_date: Optional[str] = Query(None),
    end_date: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    region: Optional[str] = Query(None),
    dataset: Dataset = Depends(get_owned_dataset),
    db: Session = Depends(get_db),
):
    engine = _get_filtered_engine(dataset, db, start_date, end_date, category, region)
    return {
        "dataset_id": dataset.id,
        "granularity": granularity,
        "series": engine.revenue_over_time(granularity=granularity),
    }


@router.get("/{dataset_id}/products")
def get_product_analytics(
    limit: int = Query(10, ge=1, le=50),
    start_date: Optional[str] = Query(None),
    end_date: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    region: Optional[str] = Query(None),
    dataset: Dataset = Depends(get_owned_dataset),
    db: Session = Depends(get_db),
):
    engine = _get_filtered_engine(dataset, db, start_date, end_date, category, region)
    perf = engine.product_performance(limit=limit)
    categories = engine.sales_by_dimension("category")
    return {"dataset_id": dataset.id, **perf, "categories": categories}


@router.get("/{dataset_id}/customers")
def get_customer_analytics(
    limit: int = Query(15, ge=1, le=100),
    dataset: Dataset = Depends(get_owned_dataset),
    db: Session = Depends(get_db),
):
    engine = _get_filtered_engine(dataset, db)
    return {"dataset_id": dataset.id, **engine.customer_analytics(limit=limit)}


@router.get("/{dataset_id}/regions")
def get_region_analytics(
    start_date: Optional[str] = Query(None),
    end_date: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    dataset: Dataset = Depends(get_owned_dataset),
    db: Session = Depends(get_db),
):
    engine = _get_filtered_engine(dataset, db, start_date, end_date, category, None)
    return {"dataset_id": dataset.id, "regions": engine.sales_by_dimension("region")}
