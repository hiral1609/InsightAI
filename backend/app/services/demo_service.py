from datetime import datetime, timedelta
from pathlib import Path
import numpy as np
import pandas as pd


def generate_demo_dataframe(seed: int = 42) -> pd.DataFrame:
    """Generate a realistic 180-day B2B/Retail sales dataset with trends, segments, and anomalies."""
    rng = np.random.default_rng(seed)
    end_date = datetime(2026, 11, 20)
    start_date = end_date - timedelta(days=179)
    dates = pd.date_range(start=start_date, end=end_date, freq="D")

    products = [
        ("Cloud Analytics Suite", "Software", 420.0, 0.58),
        ("Enterprise CRM Pro", "Software", 680.0, 0.62),
        ("Smart POS Terminal", "Hardware", 310.0, 0.34),
        ("AI Inventory Sensor", "Hardware", 185.0, 0.38),
        ("Data Pipeline Connector", "Services", 240.0, 0.52),
        ("Executive BI Onboarding", "Services", 550.0, 0.48),
        ("Wireless Barcode Scanner", "Hardware", 120.0, 0.29),
        ("Security Compliance Pack", "Software", 360.0, 0.60),
    ]
    regions = ["North America", "Europe", "Asia Pacific", "Latin America"]
    region_weights = [0.40, 0.28, 0.22, 0.10]

    # Create 65 customers with differing recency/frequency profiles
    customer_ids = [f"CUST-{1000 + i}" for i in range(1, 66)]
    vip_customers = customer_ids[:10]
    loyal_customers = customer_ids[10:28]
    potential_customers = customer_ids[28:46]
    at_risk_customers = customer_ids[46:58]
    lost_customers = customer_ids[58:]

    rows = []
    order_seq = 10001

    for day_idx, current_date in enumerate(dates):
        # Growth trend + weekly seasonality
        trend_factor = 1.0 + (day_idx / 180.0) * 0.32
        weekday_factor = 1.18 if current_date.weekday() < 5 else 0.72
        n_orders = max(3, int(rng.poisson(7 * trend_factor * weekday_factor)))

        # Inject a couple of intentional anomalies for anomaly detection showcase
        anomaly_multiplier = 1.0
        if day_idx == 75:
            anomaly_multiplier = 2.65  # Major enterprise spike
        elif day_idx == 132:
            anomaly_multiplier = 0.28  # Sudden outage / revenue drop

        for _ in range(n_orders):
            prod_name, category, base_price, margin_base = products[int(rng.integers(0, len(products)))]
            region = str(rng.choice(regions, p=region_weights))

            # Pick customer based on recency/tier
            tier_roll = rng.random()
            if day_idx > 140:
                if tier_roll < 0.42:
                    cust = str(rng.choice(vip_customers))
                elif tier_roll < 0.80:
                    cust = str(rng.choice(loyal_customers))
                else:
                    cust = str(rng.choice(potential_customers))
            elif day_idx > 90:
                if tier_roll < 0.30:
                    cust = str(rng.choice(vip_customers))
                elif tier_roll < 0.65:
                    cust = str(rng.choice(loyal_customers))
                elif tier_roll < 0.88:
                    cust = str(rng.choice(potential_customers))
                else:
                    cust = str(rng.choice(at_risk_customers))
            else:
                if tier_roll < 0.25:
                    cust = str(rng.choice(vip_customers))
                elif tier_roll < 0.50:
                    cust = str(rng.choice(loyal_customers))
                elif tier_roll < 0.70:
                    cust = str(rng.choice(at_risk_customers))
                else:
                    cust = str(rng.choice(lost_customers))

            qty = int(rng.integers(1, 7))
            if cust in vip_customers:
                qty += int(rng.integers(1, 5))

            unit_price = base_price * float(rng.uniform(0.92, 1.12))
            revenue = round(unit_price * qty * anomaly_multiplier, 2)
            margin = margin_base + float(rng.uniform(-0.06, 0.06))
            profit = round(revenue * margin, 2)

            rows.append(
                {
                    "order_id": f"ORD-{order_seq}",
                    "order_date": current_date.strftime("%Y-%m-%d"),
                    "customer_id": cust,
                    "product_name": prod_name,
                    "category": category,
                    "region": region,
                    "quantity": qty,
                    "revenue": revenue,
                    "profit": profit,
                }
            )
            order_seq += 1

    return pd.DataFrame(rows)


def ensure_sample_csv(output_path: str | Path) -> Path:
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    df = generate_demo_dataframe()
    df.to_csv(path, index=False)
    return path
