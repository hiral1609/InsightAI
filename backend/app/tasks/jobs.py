from datetime import datetime, timezone
from app.analytics.engine import AnalyticsEngine
from app.core.logging import logger
from app.database.session import SessionLocal
from app.ml.anomaly import detect_anomalies
from app.ml.forecasting import forecast_sales
from app.ml.segmentation import segment_customers
from app.models.analytics import AnalyticsResult
from app.models.dataset import Dataset
from app.services.llm_service import generate_business_insights
from app.tasks.celery_app import celery_app
from app.utils.helpers import get_role_map, load_dataset_dataframe


def run_dataset_analysis_sync(dataset_id: int) -> None:
    db = SessionLocal()
    try:
        dataset = db.query(Dataset).filter(Dataset.id == dataset_id).first()
        if not dataset:
            return
        dataset.status = "Processing"
        dataset.error_message = None
        db.commit()

        df = load_dataset_dataframe(dataset)
        role_map = get_role_map(dataset, db)
        engine = AnalyticsEngine(df, role_map)
        overview = engine.compute_overview()

        # Clear old cached results for re-analysis
        db.query(AnalyticsResult).filter(AnalyticsResult.dataset_id == dataset_id).delete()

        results_to_store = [("overview", overview)]
        try:
            results_to_store.append(("forecast_30", forecast_sales(df, role_map, horizon_days=30, model_type="xgboost")))
        except Exception as exc:
            logger.info(f"Forecasting skipped for dataset {dataset_id}: {exc}")

        try:
            results_to_store.append(("segmentation", segment_customers(df, role_map)))
        except Exception as exc:
            logger.info(f"Segmentation skipped for dataset {dataset_id}: {exc}")

        try:
            results_to_store.append(("anomalies", detect_anomalies(df, role_map)))
        except Exception as exc:
            logger.info(f"Anomaly detection skipped for dataset {dataset_id}: {exc}")

        try:
            results_to_store.append(("insights", generate_business_insights(df, role_map)))
        except Exception as exc:
            logger.info(f"Insights skipped for dataset {dataset_id}: {exc}")

        for analysis_type, payload in results_to_store:
            db.add(
                AnalyticsResult(
                    dataset_id=dataset_id,
                    analysis_type=analysis_type,
                    results_json=payload,
                )
            )

        dataset.status = "Completed"
        dataset.updated_at = datetime.now(timezone.utc)
        db.commit()
    except Exception as exc:
        logger.exception(f"Analysis failed for dataset {dataset_id}: {exc}")
        dataset = db.query(Dataset).filter(Dataset.id == dataset_id).first()
        if dataset:
            dataset.status = "Failed"
            dataset.error_message = str(exc)
            db.commit()
    finally:
        db.close()


@celery_app.task(name="insightai.analyze_dataset")
def analyze_dataset_task(dataset_id: int) -> dict:
    run_dataset_analysis_sync(dataset_id)
    return {"dataset_id": dataset_id, "status": "Completed"}
