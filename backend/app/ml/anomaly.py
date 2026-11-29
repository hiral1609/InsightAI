from typing import Any, Dict, List
import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest


def detect_anomalies(
    df: pd.DataFrame,
    role_map: Dict[str, str],
    contamination: float = 0.05,
) -> Dict[str, Any]:
    date_col = role_map.get("date")
    rev_col = role_map.get("revenue")

    if not rev_col or rev_col not in df.columns:
        raise ValueError("Anomaly detection requires a Revenue/Sales column.")

    work = df.copy()
    work[rev_col] = pd.to_numeric(work[rev_col], errors="coerce").fillna(0.0)

    anomalies: List[Dict[str, Any]] = []
    timeline: List[Dict[str, Any]] = []
    method_used = "Isolation Forest"

    if date_col and date_col in work.columns:
        work[date_col] = pd.to_datetime(work[date_col], errors="coerce")
        work = work.dropna(subset=[date_col])
        daily = (
            work.groupby(work[date_col].dt.floor("D"))
            .agg(
                revenue=(rev_col, "sum"),
                orders=(rev_col, "count"),
                avg_order=(rev_col, "mean"),
            )
            .reset_index()
            .sort_values(date_col)
        )
        daily.columns = ["date", "revenue", "orders", "avg_order"]

        if len(daily) >= 12:
            features = daily[["revenue", "orders", "avg_order"]].values.astype(float)
            iso = IsolationForest(contamination=contamination, random_state=42)
            preds = iso.fit_predict(features)
            scores = iso.decision_function(features)
            daily["is_anomaly"] = preds == -1
            daily["score"] = scores
        else:
            method_used = "Statistical Z-Score Fallback"
            mean_rev = daily["revenue"].mean()
            std_rev = max(daily["revenue"].std(), 1e-6)
            z_scores = np.abs((daily["revenue"] - mean_rev) / std_rev)
            daily["is_anomaly"] = z_scores > 2.0
            daily["score"] = -z_scores

        # Rolling baseline expected value
        daily["expected_revenue"] = (
            daily["revenue"].rolling(window=min(14, max(3, len(daily) // 3)), min_periods=1, center=True).median()
        )
        overall_std = max(float(daily["revenue"].std()), 1.0)

        for _, row in daily.iterrows():
            date_str = row["date"].strftime("%Y-%m-%d")
            actual = round(float(row["revenue"]), 2)
            expected = round(float(row["expected_revenue"]), 2)
            is_anom = bool(row["is_anomaly"])
            timeline.append(
                {
                    "date": date_str,
                    "actual": actual,
                    "expected": expected,
                    "is_anomaly": is_anom,
                }
            )
            if is_anom:
                diff = actual - expected
                deviation_ratio = abs(diff) / max(expected, 1.0)
                if deviation_ratio >= 0.8 or abs(diff) > 2.5 * overall_std:
                    severity = "High"
                elif deviation_ratio >= 0.4:
                    severity = "Medium"
                else:
                    severity = "Low"

                direction = "spike" if diff > 0 else "drop"
                metric = "Daily Revenue"
                explanation = (
                    f"Unexpected revenue {direction} of {abs(deviation_ratio) * 100:.1f}% vs. rolling baseline "
                    f"(${actual:,.2f} observed vs. ${expected:,.2f} expected across {int(row['orders'])} orders)."
                )
                anomalies.append(
                    {
                        "severity": severity,
                        "date": date_str,
                        "metric": metric,
                        "expected_value": expected,
                        "actual_value": actual,
                        "deviation_percent": round(diff / max(expected, 1.0) * 100.0, 1),
                        "explanation": explanation,
                    }
                )
    else:
        # Fallback to transaction-level anomaly detection when no date column exists
        method_used = "Statistical IQR Fallback"
        q1 = float(work[rev_col].quantile(0.25))
        q3 = float(work[rev_col].quantile(0.75))
        iqr = max(q3 - q1, 1.0)
        upper = q3 + 1.5 * iqr
        median_val = float(work[rev_col].median())
        outliers = work[work[rev_col] > upper].head(20)
        for idx, row in outliers.iterrows():
            actual = round(float(row[rev_col]), 2)
            anomalies.append(
                {
                    "severity": "High" if actual > upper * 1.5 else "Medium",
                    "date": f"Row #{idx + 1}",
                    "metric": "Order Revenue",
                    "expected_value": round(median_val, 2),
                    "actual_value": actual,
                    "deviation_percent": round(((actual - median_val) / max(median_val, 1.0)) * 100.0, 1),
                    "explanation": f"Abnormal order value (${actual:,.2f}) significantly exceeded IQR threshold (${upper:,.2f}).",
                }
            )

    anomalies.sort(key=lambda x: ({"High": 0, "Medium": 1, "Low": 2}[x["severity"]], -abs(x["deviation_percent"])))
    return {
        "method_used": method_used,
        "total_anomalies": len(anomalies),
        "anomalies": anomalies[:30],
        "timeline": timeline[-120:],
    }
