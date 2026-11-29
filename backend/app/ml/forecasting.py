from datetime import timedelta
from typing import Any, Dict
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error

try:
    from xgboost import XGBRegressor
    HAS_XGBOOST = True
except Exception:
    HAS_XGBOOST = False


def _build_time_features(dates: pd.Series, start_ordinal: int) -> np.ndarray:
    days_since = (dates - pd.Timestamp.fromordinal(start_ordinal)).dt.days.values
    dow = dates.dt.dayofweek.values
    dom = dates.dt.day.values
    month = dates.dt.month.values
    sin_w = np.sin(2 * np.pi * dow / 7.0)
    cos_w = np.cos(2 * np.pi * dow / 7.0)
    return np.column_stack([days_since, dow, dom, month, sin_w, cos_w])


def forecast_sales(
    df: pd.DataFrame,
    role_map: Dict[str, str],
    horizon_days: int = 30,
    model_type: str = "xgboost",
) -> Dict[str, Any]:
    date_col = role_map.get("date")
    rev_col = role_map.get("revenue")
    if not date_col or not rev_col or date_col not in df.columns or rev_col not in df.columns:
        raise ValueError("Forecasting requires both a Date column and a Revenue/Sales column.")

    work = df[[date_col, rev_col]].copy()
    work[date_col] = pd.to_datetime(work[date_col], errors="coerce")
    work[rev_col] = pd.to_numeric(work[rev_col], errors="coerce")
    work = work.dropna().sort_values(date_col)
    if work.empty:
        raise ValueError("No valid date/revenue records available for forecasting.")

    daily = work.groupby(work[date_col].dt.floor("D"))[rev_col].sum().reset_index()
    daily.columns = ["date", "revenue"]

    # Fill missing calendar days with 0 or interpolation if sparse
    full_idx = pd.date_range(daily["date"].min(), daily["date"].max(), freq="D")
    daily = daily.set_index("date").reindex(full_idx, fill_value=0.0).rename_axis("date").reset_index()

    n = len(daily)
    if n < 5:
        raise ValueError("At least 5 days of historical data are needed for sales forecasting.")

    start_ord = daily["date"].min().toordinal()
    X_all = _build_time_features(daily["date"], start_ord)
    y_all = daily["revenue"].values.astype(float)

    # Train/validation split for error estimation & prediction interval width
    split_idx = max(3, int(n * 0.8)) if n >= 10 else n
    X_train, y_train = X_all[:split_idx], y_all[:split_idx]
    X_val, y_val = X_all[split_idx:], y_all[split_idx:]

    chosen_model = model_type.lower()
    if chosen_model == "xgboost" and not HAS_XGBOOST:
        chosen_model = "random_forest"

    # Build future dates
    last_date = daily["date"].max()
    future_dates = pd.Series([last_date + timedelta(days=i) for i in range(1, horizon_days + 1)])
    X_future = _build_time_features(future_dates, start_ord)

    if chosen_model == "moving_average":
        window = min(14, max(3, n // 4))
        ma_series = daily["revenue"].rolling(window=window, min_periods=1).mean()
        val_preds = ma_series.values[split_idx:] if len(X_val) > 0 else ma_series.values
        y_eval = y_val if len(X_val) > 0 else y_all

        # Dampened trend + weekday seasonality adjustment
        recent_mean = float(ma_series.iloc[-1])
        prev_mean = float(ma_series.iloc[max(0, len(ma_series) - window - 1)])
        daily_drift = (recent_mean - prev_mean) / max(window, 1)
        weekday_profile = daily.groupby(daily["date"].dt.dayofweek)["revenue"].mean()
        overall_mean = max(float(daily["revenue"].mean()), 1e-6)

        future_preds = []
        for idx, dt in enumerate(future_dates, start=1):
            seasonal = float(weekday_profile.get(dt.dayofweek, overall_mean)) / overall_mean
            pred = max(0.0, (recent_mean + daily_drift * min(idx, 14) * 0.4) * seasonal)
            future_preds.append(pred)
        future_preds = np.array(future_preds)
    else:
        if chosen_model == "linear_regression":
            model = LinearRegression()
        elif chosen_model == "random_forest":
            model = RandomForestRegressor(n_estimators=160, max_depth=8, random_state=42)
        else:
            model = XGBRegressor(
                n_estimators=180,
                max_depth=4,
                learning_rate=0.06,
                subsample=0.85,
                colsample_bytree=0.85,
                random_state=42,
            )

        model.fit(X_train, y_train)
        val_preds = model.predict(X_val) if len(X_val) > 0 else model.predict(X_train)
        y_eval = y_val if len(X_val) > 0 else y_train

        # Refit on full history before projecting future
        model.fit(X_all, y_all)
        future_preds = np.maximum(0.0, model.predict(X_future))

    residuals = y_eval - val_preds
    mae = float(mean_absolute_error(y_eval, val_preds))
    rmse = float(np.sqrt(mean_squared_error(y_eval, val_preds)))
    std_err = float(np.std(residuals)) if len(residuals) > 1 else max(float(np.std(y_all)) * 0.15, 1.0)
    mean_actual = max(float(np.mean(y_eval)), 1.0)
    mape = float(np.mean(np.abs(residuals) / np.maximum(np.abs(y_eval), 1.0)) * 100.0)

    historical_rows = [
        {"date": d.strftime("%Y-%m-%d"), "actual": round(float(v), 2)}
        for d, v in zip(daily["date"].tail(90), daily["revenue"].tail(90))
    ]

    forecast_rows = []
    for idx, (dt, pred) in enumerate(zip(future_dates, future_preds), start=1):
        # Confidence band widens mildly with forecast horizon
        horizon_scale = 1.0 + (idx / max(horizon_days, 1)) * 0.45
        margin = 1.64 * std_err * horizon_scale
        forecast_rows.append(
            {
                "date": dt.strftime("%Y-%m-%d"),
                "predicted": round(float(pred), 2),
                "lower_bound": round(max(0.0, float(pred - margin)), 2),
                "upper_bound": round(float(pred + margin), 2),
            }
        )

    projected_total = float(np.sum(future_preds))
    recent_period_total = float(daily["revenue"].tail(min(horizon_days, n)).sum())
    growth_pct = (
        round(((projected_total - recent_period_total) / max(recent_period_total, 1.0)) * 100.0, 2)
        if recent_period_total > 0
        else 0.0
    )

    return {
        "horizon_days": horizon_days,
        "model_type": chosen_model,
        "model_metrics": {
            "mae": round(mae, 2),
            "rmse": round(rmse, 2),
            "mape_percent": round(min(mape, 100.0), 2),
            "historical_days": n,
            "avg_daily_revenue": round(mean_actual, 2),
        },
        "historical": historical_rows,
        "forecast": forecast_rows,
        "summary": {
            "projected_total_revenue": round(projected_total, 2),
            "projected_daily_avg": round(projected_total / max(horizon_days, 1), 2),
            "expected_change_percent": growth_pct,
        },
        "disclaimer": (
            "Forecasts are statistical estimates generated from historical sales patterns and "
            "depend on dataset completeness, seasonality stability, and external market factors."
        ),
    }
