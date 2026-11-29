import pandas as pd
import pytest
from app.analytics.engine import AnalyticsEngine
from app.services.data_processor import process_and_clean_dataset, validate_filename


def test_validate_filename_extensions():
    assert validate_filename("sales.csv") == ".csv"
    assert validate_filename("report.XLSX") == ".xlsx"
    assert validate_filename("legacy.xls") == ".xls"
    with pytest.raises(ValueError):
        validate_filename("script.py")


def test_process_and_clean_currency_duplicates_and_roles():
    csv_bytes = (
        "transaction_date,client_id,item_name,department,territory,qty,total_amount,net_profit\n"
        "2026-05-01,C1,Widget X,Software,East,2,\"$1,200.50\",\"$600.25\"\n"
        "2026-05-01,C1,Widget X,Software,East,2,\"$1,200.50\",\"$600.25\"\n"
        "2026-05-02,C2,Widget Y,Hardware,West,,\"$450.00\",\"$150.00\"\n"
    ).encode("utf-8")

    cleaned_df, col_meta, quality = process_and_clean_dataset(csv_bytes, "messy.csv")
    assert len(cleaned_df) == 2
    assert quality["duplicate_rows_removed"] == 1
    roles = {m["column_name"]: m["detected_role"] for m in col_meta}
    assert roles["transaction_date"] == "date"
    assert roles["total_amount"] == "revenue"
    assert roles["net_profit"] == "profit"
    assert roles["client_id"] == "customer"
    assert roles["item_name"] == "product"
    assert roles["qty"] == "quantity"


def test_analytics_engine_filtering_and_kpis():
    df = pd.DataFrame(
        [
            {"order_date": "2026-01-01", "customer_id": "C1", "product": "A", "category": "Software", "region": "NA", "quantity": 2, "revenue": 400.0, "profit": 200.0},
            {"order_date": "2026-01-05", "customer_id": "C2", "product": "B", "category": "Hardware", "region": "EU", "quantity": 1, "revenue": 250.0, "profit": 75.0},
            {"order_date": "2026-01-10", "customer_id": "C1", "product": "A", "category": "Software", "region": "NA", "quantity": 3, "revenue": 600.0, "profit": 300.0},
        ]
    )
    role_map = {
        "date": "order_date",
        "customer": "customer_id",
        "product": "product",
        "category": "category",
        "region": "region",
        "quantity": "quantity",
        "revenue": "revenue",
        "profit": "profit",
    }
    engine = AnalyticsEngine(df, role_map)
    overview = engine.compute_overview()
    assert overview["kpis"]["total_revenue"]["value"] == 1250.0
    assert overview["kpis"]["total_profit"]["value"] == 575.0
    assert overview["kpis"]["total_customers"]["value"] == 2.0

    filtered = engine.apply_filters(category="Software").compute_overview()
    assert filtered["kpis"]["total_revenue"]["value"] == 1000.0
    assert filtered["kpis"]["total_orders"]["value"] == 2.0
