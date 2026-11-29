import io
import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple
import pandas as pd

ALLOWED_EXTENSIONS = {".csv", ".xls", ".xlsx"}

ROLE_KEYWORDS: Dict[str, List[str]] = {
    "revenue": ["revenue", "sales", "amount", "total_amount", "total_sales", "gross_sales", "price", "total", "value"],
    "profit": ["profit", "net_profit", "margin", "gross_profit", "earnings", "income"],
    "date": ["date", "order_date", "transaction_date", "created_at", "sale_date", "invoice_date", "timestamp"],
    "customer": ["customer_id", "customer", "client_id", "client", "customer_name", "buyer", "account_id"],
    "product": ["product", "product_name", "item", "item_name", "sku", "product_id", "merchandise"],
    "quantity": ["quantity", "qty", "units", "unit_sold", "units_sold", "count", "volume"],
    "category": ["category", "product_category", "segment", "department", "type", "group"],
    "region": ["region", "country", "state", "city", "territory", "area", "market", "location"],
    "order_id": ["order_id", "invoice_id", "transaction_id", "order_no", "receipt_id"],
}


def validate_filename(filename: str) -> str:
    ext = Path(filename).suffix.lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise ValueError(f"Unsupported file format '{ext}'. Supported formats: CSV, XLS, XLSX.")
    return ext


def read_dataframe_from_bytes(data: bytes, filename: str) -> pd.DataFrame:
    ext = validate_filename(filename)
    buffer = io.BytesIO(data)
    if ext == ".csv":
        for encoding in ("utf-8", "utf-8-sig", "latin-1"):
            try:
                buffer.seek(0)
                df = pd.read_csv(buffer, encoding=encoding)
                if not df.empty or len(df.columns) > 0:
                    return df
            except UnicodeDecodeError:
                continue
        raise ValueError("Unable to decode CSV file. Ensure it uses UTF-8 or Latin-1 encoding.")
    elif ext in (".xlsx", ".xls"):
        engine = "openpyxl" if ext == ".xlsx" else "xlrd"
        try:
            return pd.read_excel(buffer, engine=engine)
        except Exception as exc:
            raise ValueError(f"Failed to read Excel file: {exc}") from exc
    raise ValueError("Unsupported file format.")


def _normalize_col_name(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", str(name).strip().lower()).strip("_")


def _try_parse_currency_series(series: pd.Series) -> pd.Series:
    if pd.api.types.is_numeric_dtype(series):
        return series
    if series.dtype == object or pd.api.types.is_string_dtype(series):
        sample = series.dropna().astype(str).head(50)
        if sample.empty:
            return series
        # Check if strings look like formatted numbers/currency e.g. "$1,250.00"
        cleaned = sample.str.replace(r"[\$,€£¥\s]", "", regex=True)
        numeric_ratio = pd.to_numeric(cleaned, errors="coerce").notna().mean()
        if numeric_ratio >= 0.8:
            full_cleaned = series.astype(str).str.replace(r"[\$,€£¥\s]", "", regex=True)
            return pd.to_numeric(full_cleaned, errors="coerce")
    return series


def _is_datetime_series(series: pd.Series, col_norm: str) -> bool:
    if pd.api.types.is_datetime64_any_dtype(series):
        return True
    if pd.api.types.is_numeric_dtype(series):
        return False
    sample = series.dropna().astype(str).head(40)
    if sample.empty:
        return False
    if any(k in col_norm for k in ("date", "time", "month", "year", "day")):
        parsed = pd.to_datetime(sample, errors="coerce", format="mixed")
        return parsed.notna().mean() >= 0.7
    # Also detect ISO/slash dates even without 'date' in column name
    date_like = sample.str.match(r"^\d{4}[-/]\d{1,2}[-/]\d{1,2}|\d{1,2}[-/]\d{1,2}[-/]\d{2,4}").mean()
    if date_like >= 0.7:
        parsed = pd.to_datetime(sample, errors="coerce", format="mixed")
        return parsed.notna().mean() >= 0.7
    return False


def detect_column_type_and_role(series: pd.Series, col_name: str, assigned_roles: set[str]) -> Tuple[str, Optional[str]]:
    norm = _normalize_col_name(col_name)

    if _is_datetime_series(series, norm):
        detected_type = "datetime"
    elif pd.api.types.is_numeric_dtype(series):
        detected_type = "numerical"
    elif series.nunique(dropna=True) <= max(50, int(len(series) * 0.3)):
        detected_type = "categorical"
    else:
        detected_type = "text"

    detected_role: Optional[str] = None
    # Exact / priority keyword match
    for role, keywords in ROLE_KEYWORDS.items():
        if role in assigned_roles:
            continue
        if norm in keywords:
            if role in ("revenue", "profit", "quantity") and detected_type != "numerical":
                continue
            if role == "date" and detected_type != "datetime":
                continue
            detected_role = role
            break

    # Substring fallback match
    if detected_role is None:
        for role, keywords in ROLE_KEYWORDS.items():
            if role in assigned_roles:
                continue
            if any(kw in norm for kw in keywords):
                if role in ("revenue", "profit", "quantity") and detected_type != "numerical":
                    continue
                if role == "date" and detected_type != "datetime":
                    continue
                detected_role = role
                break

    return detected_type, detected_role


def process_and_clean_dataset(
    raw_bytes: bytes,
    filename: str,
    manual_mappings: Optional[Dict[str, Optional[str]]] = None,
) -> Tuple[pd.DataFrame, List[Dict[str, Any]], Dict[str, Any]]:
    df_raw = read_dataframe_from_bytes(raw_bytes, filename)
    if df_raw.empty:
        raise ValueError("The uploaded dataset contains no rows.")
    if len(df_raw.columns) < 2:
        raise ValueError("The dataset must contain at least 2 columns.")

    # Clean column headers
    df = df_raw.copy()
    df.columns = [str(c).strip() for c in df.columns]

    raw_rows = len(df)
    raw_missing_total = int(df.isna().sum().sum())
    duplicate_rows = int(df.duplicated().sum())

    # Drop completely empty rows & exact duplicates
    df = df.dropna(how="all")
    df = df.drop_duplicates()

    # Coerce currency/numeric strings
    for col in df.columns:
        df[col] = _try_parse_currency_series(df[col])

    # Detect types & roles
    assigned_roles: set[str] = set()
    column_metadata: List[Dict[str, Any]] = []

    if manual_mappings:
        for col, role in manual_mappings.items():
            if role:
                assigned_roles.add(role)

    for col in df.columns:
        series = df[col]
        missing_count = int(series.isna().sum())
        unique_count = int(series.nunique(dropna=True))

        detected_type, auto_role = detect_column_type_and_role(series, col, assigned_roles)
        if manual_mappings and col in manual_mappings:
            role = manual_mappings[col]
        else:
            role = auto_role
            if role:
                assigned_roles.add(role)

        # Clean column values based on type
        if detected_type == "datetime" or role == "date":
            df[col] = pd.to_datetime(df[col], errors="coerce", format="mixed")
            detected_type = "datetime"
        elif detected_type == "numerical" or role in ("revenue", "profit", "quantity"):
            df[col] = pd.to_numeric(df[col], errors="coerce")
            if df[col].isna().any():
                median_val = df[col].median()
                fill_val = 0.0 if pd.isna(median_val) else float(median_val)
                df[col] = df[col].fillna(fill_val)
            detected_type = "numerical"
        else:
            df[col] = df[col].fillna("Unknown").astype(str).str.strip()

        column_metadata.append(
            {
                "column_name": col,
                "detected_type": detected_type,
                "detected_role": role,
                "missing_count": missing_count,
                "unique_count": unique_count,
            }
        )

    # Drop rows with invalid dates if a date column exists
    date_cols = [m["column_name"] for m in column_metadata if m["detected_role"] == "date"]
    invalid_dates_dropped = 0
    if date_cols:
        before = len(df)
        df = df.dropna(subset=[date_cols[0]])
        invalid_dates_dropped = before - len(df)
        df = df.sort_values(by=date_cols[0]).reset_index(drop=True)

    numerical_cols = [m["column_name"] for m in column_metadata if m["detected_type"] == "numerical"]
    categorical_cols = [m["column_name"] for m in column_metadata if m["detected_type"] == "categorical"]
    datetime_cols = [m["column_name"] for m in column_metadata if m["detected_type"] == "datetime"]

    total_cells = max(raw_rows * len(df.columns), 1)
    completeness_score = round(max(0.0, 100.0 * (1.0 - raw_missing_total / total_cells)), 2)

    quality_report = {
        "raw_rows": raw_rows,
        "cleaned_rows": len(df),
        "column_count": len(df.columns),
        "missing_values_total": raw_missing_total,
        "duplicate_rows_removed": duplicate_rows,
        "invalid_dates_removed": invalid_dates_dropped,
        "completeness_score": completeness_score,
        "numerical_columns": numerical_cols,
        "categorical_columns": categorical_cols,
        "datetime_columns": datetime_cols,
        "detected_roles": {m["detected_role"]: m["column_name"] for m in column_metadata if m["detected_role"]},
        "missing_by_column": {m["column_name"]: m["missing_count"] for m in column_metadata},
    }

    return df, column_metadata, quality_report
