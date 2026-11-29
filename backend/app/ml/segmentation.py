from typing import Any, Dict, List, Optional
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

SEGMENT_PROFILES = {
    "VIP Customers": "High-spending, frequent buyers with recent purchases. Prioritize white-glove retention and exclusive perks.",
    "Loyal Customers": "Consistent repeat customers driving dependable recurring revenue. Ideal for loyalty rewards and cross-selling.",
    "Potential Customers": "Recent or growing buyers with moderate frequency. Nurture with targeted onboarding and bundle offers.",
    "At-Risk Customers": "Previously active customers whose purchase recency or frequency has slipped. Launch win-back campaigns.",
    "Lost Customers": "Long-inactive customers with low recent engagement. Test automated reactivation incentives.",
}


def segment_customers(
    df: pd.DataFrame,
    role_map: Dict[str, str],
    n_clusters: Optional[int] = None,
) -> Dict[str, Any]:
    cust_col = role_map.get("customer")
    rev_col = role_map.get("revenue")
    date_col = role_map.get("date")
    order_col = role_map.get("order_id")

    if not cust_col or not rev_col or cust_col not in df.columns or rev_col not in df.columns:
        raise ValueError("Customer segmentation requires Customer and Revenue columns.")

    work = df.copy()
    work[rev_col] = pd.to_numeric(work[rev_col], errors="coerce").fillna(0.0)

    if date_col and date_col in work.columns:
        work[date_col] = pd.to_datetime(work[date_col], errors="coerce")
        ref_date = work[date_col].max()
        if pd.isna(ref_date):
            ref_date = pd.Timestamp.utcnow()
    else:
        ref_date = pd.Timestamp.utcnow()

    rfm_rows = []
    for cust_id, grp in work.groupby(cust_col):
        monetary = float(grp[rev_col].sum())
        frequency = int(grp[order_col].nunique()) if order_col and order_col in grp.columns else int(len(grp))
        if date_col and date_col in grp.columns and grp[date_col].notna().any():
            recency = max(0, int((ref_date - grp[date_col].max()).days))
        else:
            recency = 30
        rfm_rows.append(
            {
                "customer_id": str(cust_id),
                "recency": recency,
                "frequency": frequency,
                "monetary": round(monetary, 2),
                "avg_order_value": round(monetary / max(frequency, 1), 2),
            }
        )

    rfm_df = pd.DataFrame(rfm_rows)
    total_customers = len(rfm_df)
    if total_customers < 3:
        raise ValueError("At least 3 distinct customers are required for K-Means segmentation.")

    k = n_clusters or min(5, max(2, total_customers // 4))
    k = min(k, total_customers)

    features = rfm_df[["recency", "frequency", "monetary"]].values.astype(float)
    scaler = StandardScaler()
    scaled = scaler.fit_transform(features)

    kmeans = KMeans(n_clusters=k, n_init=10, random_state=42)
    rfm_df["cluster"] = kmeans.fit_predict(scaled)

    # Rank clusters by composite RFM health (high monetary + high frequency - high recency)
    cluster_stats = rfm_df.groupby("cluster").agg(
        recency_mean=("recency", "mean"),
        frequency_mean=("frequency", "mean"),
        monetary_mean=("monetary", "mean"),
    ).reset_index()

    def _norm_col(s: pd.Series, invert: bool = False) -> pd.Series:
        rng = s.max() - s.min()
        if rng == 0:
            return pd.Series(np.ones(len(s)) * 0.5, index=s.index)
        normed = (s - s.min()) / rng
        return 1.0 - normed if invert else normed

    cluster_stats["score"] = (
        0.45 * _norm_col(cluster_stats["monetary_mean"])
        + 0.30 * _norm_col(cluster_stats["frequency_mean"])
        + 0.25 * _norm_col(cluster_stats["recency_mean"], invert=True)
    )
    cluster_stats = cluster_stats.sort_values("score", ascending=False).reset_index(drop=True)

    ordered_labels = [
        "VIP Customers",
        "Loyal Customers",
        "Potential Customers",
        "At-Risk Customers",
        "Lost Customers",
    ]
    if k == 2:
        chosen_labels = ["VIP Customers", "At-Risk Customers"]
    elif k == 3:
        chosen_labels = ["VIP Customers", "Loyal Customers", "At-Risk Customers"]
    elif k == 4:
        chosen_labels = ["VIP Customers", "Loyal Customers", "Potential Customers", "At-Risk Customers"]
    else:
        chosen_labels = ordered_labels[:k]

    cluster_to_name = {
        int(row["cluster"]): chosen_labels[idx] if idx < len(chosen_labels) else f"Segment {idx + 1}"
        for idx, row in cluster_stats.iterrows()
    }
    rfm_df["segment"] = rfm_df["cluster"].map(cluster_to_name)

    segments_summary: List[Dict[str, Any]] = []
    for seg_name in chosen_labels:
        sub = rfm_df[rfm_df["segment"] == seg_name]
        if sub.empty:
            continue
        count = len(sub)
        segments_summary.append(
            {
                "segment": seg_name,
                "customer_count": count,
                "percentage": round((count / total_customers) * 100.0, 2),
                "total_revenue": round(float(sub["monetary"].sum()), 2),
                "avg_purchase_value": round(float(sub["avg_order_value"].mean()), 2),
                "avg_monetary": round(float(sub["monetary"].mean()), 2),
                "avg_frequency": round(float(sub["frequency"].mean()), 2),
                "avg_recency_days": round(float(sub["recency"].mean()), 1),
                "insight": SEGMENT_PROFILES.get(seg_name, "Distinct customer behavior cohort."),
            }
        )

    # Cap scatter points to keep chart responsive
    sample_points = rfm_df.sort_values("monetary", ascending=False).head(250)[
        ["customer_id", "recency", "frequency", "monetary", "avg_order_value", "segment"]
    ].to_dict(orient="records")

    insights = []
    if segments_summary:
        top_seg = max(segments_summary, key=lambda x: x["total_revenue"])
        insights.append(
            f"{top_seg['segment']} represent {top_seg['percentage']}% of customers ({top_seg['customer_count']}) "
            f"and generate ${top_seg['total_revenue']:,.2f} in total revenue."
        )
        at_risk = [s for s in segments_summary if s["segment"] in ("At-Risk Customers", "Lost Customers")]
        if at_risk:
            at_risk_count = sum(s["customer_count"] for s in at_risk)
            insights.append(
                f"{at_risk_count} customers are in At-Risk/Lost segments with high recency; targeted win-back offers could recover recurring revenue."
            )

    return {
        "total_customers": total_customers,
        "segments": segments_summary,
        "customer_points": sample_points,
        "insights": insights,
    }
