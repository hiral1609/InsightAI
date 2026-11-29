from typing import Any, Dict, List, Optional
import numpy as np
import pandas as pd


def _fmt_currency(val: float) -> str:
    if abs(val) >= 1_000_000:
        return f"${val / 1_000_000:,.2f}M"
    if abs(val) >= 1_000:
        return f"${val:,.2f}"
    return f"${val:,.2f}"


def _fmt_number(val: float) -> str:
    if float(val).is_integer():
        return f"{int(val):,}"
    return f"{val:,.2f}"


def _pct_change(current: float, previous: float) -> Optional[float]:
    if previous == 0:
        return None
    return round(((current - previous) / abs(previous)) * 100.0, 2)


def _trend_dir(change: Optional[float]) -> str:
    if change is None:
        return "neutral"
    if change > 0.5:
        return "up"
    if change < -0.5:
        return "down"
    return "neutral"


class AnalyticsEngine:
    """Reusable analytics engine computing real metrics from uploaded Pandas DataFrames."""

    def __init__(self, df: pd.DataFrame, role_map: Dict[str, str]):
        self.df = df.copy()
        self.role_map = role_map
        self._prepare()

    def _prepare(self) -> None:
        date_col = self.role_map.get("date")
        if date_col and date_col in self.df.columns:
            self.df[date_col] = pd.to_datetime(self.df[date_col], errors="coerce")
            self.df = self.df.dropna(subset=[date_col]).sort_values(date_col)

        for num_role in ("revenue", "profit", "quantity"):
            col = self.role_map.get(num_role)
            if col and col in self.df.columns:
                self.df[col] = pd.to_numeric(self.df[col], errors="coerce").fillna(0.0)

    def apply_filters(
        self,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        category: Optional[str] = None,
        region: Optional[str] = None,
    ) -> "AnalyticsEngine":
        filtered = self.df.copy()
        date_col = self.role_map.get("date")
        cat_col = self.role_map.get("category")
        reg_col = self.role_map.get("region")

        if date_col and date_col in filtered.columns:
            if start_date:
                filtered = filtered[filtered[date_col] >= pd.to_datetime(start_date)]
            if end_date:
                filtered = filtered[filtered[date_col] <= pd.to_datetime(end_date)]
        if category and category != "All" and cat_col and cat_col in filtered.columns:
            filtered = filtered[filtered[cat_col].astype(str) == category]
        if region and region != "All" and reg_col and reg_col in filtered.columns:
            filtered = filtered[filtered[reg_col].astype(str) == region]

        return AnalyticsEngine(filtered, self.role_map)

    def available_filters(self) -> Dict[str, List[str]]:
        cat_col = self.role_map.get("category")
        reg_col = self.role_map.get("region")
        categories = (
            sorted(self.df[cat_col].dropna().astype(str).unique().tolist())[:50]
            if cat_col and cat_col in self.df.columns
            else []
        )
        regions = (
            sorted(self.df[reg_col].dropna().astype(str).unique().tolist())[:50]
            if reg_col and reg_col in self.df.columns
            else []
        )
        return {"categories": categories, "regions": regions}

    def compute_overview(self) -> Dict[str, Any]:
        rev_col = self.role_map.get("revenue")
        profit_col = self.role_map.get("profit")
        qty_col = self.role_map.get("quantity")
        date_col = self.role_map.get("date")
        cust_col = self.role_map.get("customer")
        order_col = self.role_map.get("order_id")

        n_rows = len(self.df)
        total_revenue = float(self.df[rev_col].sum()) if rev_col and rev_col in self.df.columns else 0.0
        total_profit = float(self.df[profit_col].sum()) if profit_col and profit_col in self.df.columns else 0.0
        total_quantity = float(self.df[qty_col].sum()) if qty_col and qty_col in self.df.columns else float(n_rows)
        total_orders = (
            int(self.df[order_col].nunique())
            if order_col and order_col in self.df.columns
            else n_rows
        )
        total_customers = (
            int(self.df[cust_col].nunique())
            if cust_col and cust_col in self.df.columns
            else 0
        )
        aov = total_revenue / total_orders if total_orders > 0 else 0.0
        profit_margin_avg = (total_profit / total_revenue * 100.0) if total_revenue > 0 and profit_col else 0.0

        # Period-over-period comparison (second half vs first half of available timeline)
        rev_change = profit_change = orders_change = aov_change = cust_change = qty_change = None
        min_date = max_date = None
        if date_col and date_col in self.df.columns and not self.df.empty:
            min_dt = self.df[date_col].min()
            max_dt = self.df[date_col].max()
            min_date = min_dt.strftime("%Y-%m-%d")
            max_date = max_dt.strftime("%Y-%m-%d")
            mid_dt = min_dt + (max_dt - min_dt) / 2
            prev_df = self.df[self.df[date_col] <= mid_dt]
            curr_df = self.df[self.df[date_col] > mid_dt]

            if not prev_df.empty and not curr_df.empty:
                prev_rev = float(prev_df[rev_col].sum()) if rev_col else 0.0
                curr_rev = float(curr_df[rev_col].sum()) if rev_col else 0.0
                rev_change = _pct_change(curr_rev, prev_rev)

                if profit_col:
                    profit_change = _pct_change(float(curr_df[profit_col].sum()), float(prev_df[profit_col].sum()))
                prev_orders = int(prev_df[order_col].nunique()) if order_col else len(prev_df)
                curr_orders = int(curr_df[order_col].nunique()) if order_col else len(curr_df)
                orders_change = _pct_change(curr_orders, prev_orders)

                prev_qty = float(prev_df[qty_col].sum()) if qty_col else float(len(prev_df))
                curr_qty = float(curr_df[qty_col].sum()) if qty_col else float(len(curr_df))
                qty_change = _pct_change(curr_qty, prev_qty)

                prev_aov = prev_rev / prev_orders if prev_orders > 0 else 0.0
                curr_aov = curr_rev / curr_orders if curr_orders > 0 else 0.0
                aov_change = _pct_change(curr_aov, prev_aov)

                if cust_col:
                    cust_change = _pct_change(int(curr_df[cust_col].nunique()), int(prev_df[cust_col].nunique()))

        kpis = {
            "total_revenue": {
                "label": "Total Revenue",
                "value": round(total_revenue, 2),
                "formatted_value": _fmt_currency(total_revenue),
                "change_percent": rev_change,
                "trend": _trend_dir(rev_change),
            },
            "total_sales": {
                "label": "Total Sales (Units)",
                "value": round(total_quantity, 2),
                "formatted_value": _fmt_number(total_quantity),
                "change_percent": qty_change,
                "trend": _trend_dir(qty_change),
            },
            "total_profit": {
                "label": "Total Profit",
                "value": round(total_profit, 2),
                "formatted_value": _fmt_currency(total_profit),
                "change_percent": profit_change,
                "trend": _trend_dir(profit_change),
            },
            "total_orders": {
                "label": "Total Orders",
                "value": float(total_orders),
                "formatted_value": _fmt_number(total_orders),
                "change_percent": orders_change,
                "trend": _trend_dir(orders_change),
            },
            "average_order_value": {
                "label": "Avg Order Value",
                "value": round(aov, 2),
                "formatted_value": _fmt_currency(aov),
                "change_percent": aov_change,
                "trend": _trend_dir(aov_change),
            },
            "total_customers": {
                "label": "Total Customers",
                "value": float(total_customers),
                "formatted_value": _fmt_number(total_customers),
                "change_percent": cust_change,
                "trend": _trend_dir(cust_change),
            },
        }

        return {
            "kpis": kpis,
            "date_range": {"min_date": min_date, "max_date": max_date},
            "filters": self.available_filters(),
            "revenue_over_time": self.revenue_over_time(),
            "sales_by_product": self.product_performance(limit=10)["top_products"],
            "sales_by_category": self.sales_by_dimension("category"),
            "sales_by_region": self.sales_by_dimension("region"),
            "customer_growth": self.customer_growth(),
            "profit_margin_avg": round(profit_margin_avg, 2),
            "total_quantity_sold": round(total_quantity, 2),
            "summary_stats": {
                "row_count": n_rows,
                "revenue_growth_pct": rev_change,
                "profit_growth_pct": profit_change,
                "order_growth_pct": orders_change,
                "avg_profit_margin_pct": round(profit_margin_avg, 2),
            },
        }

    def revenue_over_time(self, granularity: str = "daily") -> List[Dict[str, Any]]:
        date_col = self.role_map.get("date")
        rev_col = self.role_map.get("revenue")
        profit_col = self.role_map.get("profit")
        qty_col = self.role_map.get("quantity")
        order_col = self.role_map.get("order_id")

        if not date_col or date_col not in self.df.columns or self.df.empty:
            return []

        df = self.df.copy()
        if granularity == "monthly":
            df["period"] = df[date_col].dt.to_period("M").astype(str)
        elif granularity == "yearly":
            df["period"] = df[date_col].dt.to_period("Y").astype(str)
        else:
            df["period"] = df[date_col].dt.strftime("%Y-%m-%d")

        agg_spec: Dict[str, Any] = {}
        if rev_col and rev_col in df.columns:
            agg_spec[rev_col] = "sum"
        if profit_col and profit_col in df.columns:
            agg_spec[profit_col] = "sum"
        if qty_col and qty_col in df.columns:
            agg_spec[qty_col] = "sum"

        grouped = df.groupby("period", as_index=False).agg(agg_spec) if agg_spec else df.groupby("period", as_index=False).size()
        order_counts = (
            df.groupby("period")[order_col].nunique().reset_index(name="orders")
            if order_col and order_col in df.columns
            else df.groupby("period").size().reset_index(name="orders")
        )
        merged = grouped.merge(order_counts, on="period", how="left").sort_values("period")

        results = []
        for _, row in merged.iterrows():
            results.append(
                {
                    "date": str(row["period"]),
                    "revenue": round(float(row[rev_col]), 2) if rev_col and rev_col in merged.columns else 0.0,
                    "profit": round(float(row[profit_col]), 2) if profit_col and profit_col in merged.columns else 0.0,
                    "sales": round(float(row[qty_col]), 2) if qty_col and qty_col in merged.columns else float(row["orders"]),
                    "orders": int(row["orders"]),
                }
            )
        return results

    def product_performance(self, limit: int = 10) -> Dict[str, Any]:
        prod_col = self.role_map.get("product")
        rev_col = self.role_map.get("revenue")
        profit_col = self.role_map.get("profit")
        qty_col = self.role_map.get("quantity")

        if not prod_col or prod_col not in self.df.columns or self.df.empty:
            return {"top_products": [], "worst_products": []}

        df = self.df
        rows = []
        for prod, grp in df.groupby(prod_col):
            rev = float(grp[rev_col].sum()) if rev_col and rev_col in grp.columns else 0.0
            prof = float(grp[profit_col].sum()) if profit_col and profit_col in grp.columns else 0.0
            qty = float(grp[qty_col].sum()) if qty_col and qty_col in grp.columns else float(len(grp))
            margin = (prof / rev * 100.0) if rev > 0 and profit_col else 0.0
            rows.append(
                {
                    "name": str(prod),
                    "revenue": round(rev, 2),
                    "profit": round(prof, 2),
                    "quantity": round(qty, 2),
                    "orders": int(len(grp)),
                    "profit_margin": round(margin, 2),
                }
            )

        sorted_desc = sorted(rows, key=lambda x: x["revenue"], reverse=True)
        sorted_asc = sorted(rows, key=lambda x: x["revenue"])
        return {
            "top_products": sorted_desc[:limit],
            "worst_products": sorted_asc[:min(limit, 5)],
        }

    def sales_by_dimension(self, role: str) -> List[Dict[str, Any]]:
        dim_col = self.role_map.get(role)
        rev_col = self.role_map.get("revenue")
        profit_col = self.role_map.get("profit")
        qty_col = self.role_map.get("quantity")

        if not dim_col or dim_col not in self.df.columns or self.df.empty:
            return []

        rows = []
        total_rev = float(self.df[rev_col].sum()) if rev_col and rev_col in self.df.columns else 0.0
        for name, grp in self.df.groupby(dim_col):
            rev = float(grp[rev_col].sum()) if rev_col and rev_col in grp.columns else 0.0
            prof = float(grp[profit_col].sum()) if profit_col and profit_col in grp.columns else 0.0
            qty = float(grp[qty_col].sum()) if qty_col and qty_col in grp.columns else float(len(grp))
            share = (rev / total_rev * 100.0) if total_rev > 0 else 0.0
            rows.append(
                {
                    "name": str(name),
                    "revenue": round(rev, 2),
                    "profit": round(prof, 2),
                    "quantity": round(qty, 2),
                    "orders": int(len(grp)),
                    "share_percent": round(share, 2),
                }
            )
        return sorted(rows, key=lambda x: x["revenue"], reverse=True)

    def customer_analytics(self, limit: int = 15) -> Dict[str, Any]:
        cust_col = self.role_map.get("customer")
        rev_col = self.role_map.get("revenue")
        profit_col = self.role_map.get("profit")
        date_col = self.role_map.get("date")
        order_col = self.role_map.get("order_id")

        if not cust_col or cust_col not in self.df.columns or self.df.empty:
            return {"top_customers": [], "avg_purchase_frequency": 0.0, "customer_growth": []}

        rows = []
        for cust, grp in self.df.groupby(cust_col):
            rev = float(grp[rev_col].sum()) if rev_col and rev_col in grp.columns else 0.0
            prof = float(grp[profit_col].sum()) if profit_col and profit_col in grp.columns else 0.0
            freq = int(grp[order_col].nunique()) if order_col and order_col in grp.columns else int(len(grp))
            last_order = grp[date_col].max().strftime("%Y-%m-%d") if date_col and date_col in grp.columns else None
            rows.append(
                {
                    "customer_id": str(cust),
                    "revenue": round(rev, 2),
                    "profit": round(prof, 2),
                    "orders": freq,
                    "avg_order_value": round(rev / freq, 2) if freq > 0 else 0.0,
                    "last_order_date": last_order,
                }
            )
        top = sorted(rows, key=lambda x: x["revenue"], reverse=True)[:limit]
        avg_freq = round(float(np.mean([r["orders"] for r in rows])), 2) if rows else 0.0
        return {
            "top_customers": top,
            "avg_purchase_frequency": avg_freq,
            "customer_growth": self.customer_growth(),
        }

    def customer_growth(self) -> List[Dict[str, Any]]:
        date_col = self.role_map.get("date")
        cust_col = self.role_map.get("customer")
        if not date_col or not cust_col or date_col not in self.df.columns or cust_col not in self.df.columns or self.df.empty:
            return []

        df = self.df.copy()
        df["month"] = df[date_col].dt.to_period("M").astype(str)
        first_seen = df.groupby(cust_col)["month"].min().reset_index().groupby("month").size().reset_index(name="new_customers")
        active = df.groupby("month")[cust_col].nunique().reset_index(name="active_customers")
        merged = active.merge(first_seen, on="month", how="left").fillna(0).sort_values("month")
        merged["cumulative_customers"] = merged["new_customers"].cumsum()

        return [
            {
                "month": str(r["month"]),
                "active_customers": int(r["active_customers"]),
                "new_customers": int(r["new_customers"]),
                "cumulative_customers": int(r["cumulative_customers"]),
            }
            for _, r in merged.iterrows()
        ]
