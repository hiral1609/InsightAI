import io
import pandas as pd
from sqlalchemy.orm import Session
from app.models.dataset import Dataset, DatasetColumn
from app.services.storage import storage_service


def load_dataset_dataframe(dataset: Dataset) -> pd.DataFrame:
    path = dataset.cleaned_file_path or dataset.file_path
    raw_bytes = storage_service.read_bytes(path)
    df = pd.read_csv(io.BytesIO(raw_bytes))
    return df


def get_role_map(dataset: Dataset, db: Session) -> dict[str, str]:
    cols = db.query(DatasetColumn).filter(DatasetColumn.dataset_id == dataset.id).all()
    role_map: dict[str, str] = {}
    for c in cols:
        if c.detected_role and c.detected_role not in role_map:
            role_map[c.detected_role] = c.column_name
    return role_map
