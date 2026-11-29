import uuid
from typing import List, Optional
from fastapi import APIRouter, BackgroundTasks, Depends, File, Form, HTTPException, UploadFile, status
from sqlalchemy.orm import Session, joinedload
from app.api.deps import get_current_user, get_owned_dataset
from app.core.config import get_settings
from app.database.session import get_db
from app.models.dataset import Dataset, DatasetColumn
from app.models.user import User
from app.schemas.dataset import DatasetOut, DatasetPreviewOut, DatasetUpdate
from app.services.data_processor import process_and_clean_dataset, validate_filename
from app.services.demo_service import generate_demo_dataframe
from app.services.storage import storage_service
from app.tasks.jobs import analyze_dataset_task, run_dataset_analysis_sync
from app.utils.helpers import load_dataset_dataframe

router = APIRouter(prefix="/api/datasets", tags=["Datasets"])
settings = get_settings()


def _trigger_analysis(dataset_id: int, background_tasks: BackgroundTasks) -> None:
    if settings.CELERY_TASK_ALWAYS_EAGER:
        background_tasks.add_task(run_dataset_analysis_sync, dataset_id)
    else:
        try:
            analyze_dataset_task.delay(dataset_id)
        except Exception:
            background_tasks.add_task(run_dataset_analysis_sync, dataset_id)


@router.post("/upload", response_model=DatasetOut, status_code=status.HTTP_201_CREATED)
async def upload_dataset(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...),
    name: Optional[str] = Form(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if not file.filename:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Filename is required.")

    try:
        validate_filename(file.filename)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc))

    raw_bytes = await file.read()
    if len(raw_bytes) == 0:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Uploaded file is empty.")
    if len(raw_bytes) > settings.max_upload_size_bytes:
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail=f"File size exceeds {settings.MAX_UPLOAD_SIZE_MB}MB limit.",
        )

    try:
        cleaned_df, col_meta, quality_report = process_and_clean_dataset(raw_bytes, file.filename)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc))

    uid = uuid.uuid4().hex[:12]
    raw_key = f"datasets/{current_user.id}/{uid}_{file.filename}"
    cleaned_key = f"datasets/{current_user.id}/{uid}_cleaned.csv"

    raw_path = storage_service.save_bytes(raw_key, raw_bytes)
    cleaned_csv = cleaned_df.to_csv(index=False).encode("utf-8")
    cleaned_path = storage_service.save_bytes(cleaned_key, cleaned_csv)

    dataset_name = (name or file.filename.rsplit(".", 1)[0]).strip()
    dataset = Dataset(
        user_id=current_user.id,
        name=dataset_name,
        original_filename=file.filename,
        file_path=raw_path,
        cleaned_file_path=cleaned_path,
        file_size=len(raw_bytes),
        row_count=len(cleaned_df),
        column_count=len(cleaned_df.columns),
        status="Uploaded",
        quality_report=quality_report,
    )
    db.add(dataset)
    db.flush()

    for col in col_meta:
        db.add(DatasetColumn(dataset_id=dataset.id, **col))

    db.commit()
    db.refresh(dataset)
    _trigger_analysis(dataset.id, background_tasks)
    return dataset


@router.post("/demo", response_model=DatasetOut, status_code=status.HTTP_201_CREATED)
def load_demo_dataset(
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    existing_demo = (
        db.query(Dataset)
        .options(joinedload(Dataset.columns))
        .filter(Dataset.user_id == current_user.id, Dataset.is_demo == 1)
        .first()
    )
    if existing_demo:
        if existing_demo.status != "Completed":
            run_dataset_analysis_sync(existing_demo.id)
            db.refresh(existing_demo)
        return existing_demo

    demo_df = generate_demo_dataframe()
    raw_bytes = demo_df.to_csv(index=False).encode("utf-8")
    cleaned_df, col_meta, quality_report = process_and_clean_dataset(raw_bytes, "retail_sales_demo.csv")

    uid = uuid.uuid4().hex[:12]
    raw_path = storage_service.save_bytes(f"datasets/{current_user.id}/{uid}_retail_sales_demo.csv", raw_bytes)
    cleaned_path = storage_service.save_bytes(
        f"datasets/{current_user.id}/{uid}_demo_cleaned.csv",
        cleaned_df.to_csv(index=False).encode("utf-8"),
    )

    dataset = Dataset(
        user_id=current_user.id,
        name="Global Retail & SaaS Demo Dataset",
        original_filename="retail_sales_demo.csv",
        file_path=raw_path,
        cleaned_file_path=cleaned_path,
        file_size=len(raw_bytes),
        row_count=len(cleaned_df),
        column_count=len(cleaned_df.columns),
        status="Uploaded",
        quality_report=quality_report,
        is_demo=1,
    )
    db.add(dataset)
    db.flush()

    for col in col_meta:
        db.add(DatasetColumn(dataset_id=dataset.id, **col))
    db.commit()
    db.refresh(dataset)

    # Run synchronously for instant demo exploration
    run_dataset_analysis_sync(dataset.id)
    db.refresh(dataset)
    return dataset


@router.get("", response_model=List[DatasetOut])
def list_datasets(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    query = db.query(Dataset).options(joinedload(Dataset.columns))
    if current_user.role != "admin":
        query = query.filter(Dataset.user_id == current_user.id)
    else:
        query = query.filter(Dataset.user_id == current_user.id)
    return query.order_by(Dataset.created_at.desc()).all()


@router.get("/{dataset_id}", response_model=DatasetOut)
def get_dataset(
    dataset: Dataset = Depends(get_owned_dataset),
    db: Session = Depends(get_db),
):
    return (
        db.query(Dataset)
        .options(joinedload(Dataset.columns))
        .filter(Dataset.id == dataset.id)
        .first()
    )


@router.get("/{dataset_id}/preview", response_model=DatasetPreviewOut)
def preview_dataset(
    limit: int = 25,
    dataset: Dataset = Depends(get_owned_dataset),
    db: Session = Depends(get_db),
):
    df = load_dataset_dataframe(dataset)
    preview_df = df.head(min(max(limit, 1), 100)).fillna("")
    cols = db.query(DatasetColumn).filter(DatasetColumn.dataset_id == dataset.id).all()
    return DatasetPreviewOut(
        dataset_id=dataset.id,
        columns=cols,
        preview_rows=preview_df.to_dict(orient="records"),
        quality_report=dataset.quality_report or {},
    )


@router.patch("/{dataset_id}", response_model=DatasetOut)
def update_dataset(
    payload: DatasetUpdate,
    background_tasks: BackgroundTasks,
    dataset: Dataset = Depends(get_owned_dataset),
    db: Session = Depends(get_db),
):
    if payload.name is not None:
        dataset.name = payload.name.strip()

    if payload.column_mappings is not None:
        cols = db.query(DatasetColumn).filter(DatasetColumn.dataset_id == dataset.id).all()
        for col in cols:
            if col.column_name in payload.column_mappings:
                col.detected_role = payload.column_mappings[col.column_name] or None
        db.commit()
        run_dataset_analysis_sync(dataset.id)

    db.commit()
    db.refresh(dataset)
    return (
        db.query(Dataset)
        .options(joinedload(Dataset.columns))
        .filter(Dataset.id == dataset.id)
        .first()
    )


@router.post("/{dataset_id}/reanalyze", response_model=DatasetOut)
def reanalyze_dataset(
    background_tasks: BackgroundTasks,
    dataset: Dataset = Depends(get_owned_dataset),
    db: Session = Depends(get_db),
):
    dataset.status = "Processing"
    db.commit()
    run_dataset_analysis_sync(dataset.id)
    db.refresh(dataset)
    return (
        db.query(Dataset)
        .options(joinedload(Dataset.columns))
        .filter(Dataset.id == dataset.id)
        .first()
    )


@router.delete("/{dataset_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_dataset(
    dataset: Dataset = Depends(get_owned_dataset),
    db: Session = Depends(get_db),
):
    storage_service.delete_file(dataset.file_path)
    if dataset.cleaned_file_path:
        storage_service.delete_file(dataset.cleaned_file_path)
    db.delete(dataset)
    db.commit()
    return None
