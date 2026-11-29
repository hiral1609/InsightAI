import json
from typing import Any, Dict, List, Optional
import httpx
import pandas as pd
from app.analytics.engine import AnalyticsEngine
from app.core.config import get_settings
from app.core.logging import logger
from app.ml.anomaly import detect_anomalies
from app.ml.forecasting import forecast_sales
from app.ml.segmentation import segment_customers

settings = get_settings()


def compute_grounded_context(df: pd.DataFrame, role_map: Dict[str, str]) -> Dict[str, Any]:
    """Calculate all statistics in Python before passing anything to an LLM or rule engine."""
    engine = AnalyticsEngine(df, role_map)
    overview = engine.compute_overview()
    products = engine.product_performance(limit=5)
    customers = engine.customer_analytics(limit=5)
    regions = engine.sales_by_dimension("region")
    categories = engine.sales_by_dimension("category")
    monthly = engine.revenue_over_time("monthly")

    anomalies_data = {"total_anomalies": 0, "anomalies": []}
    try:
        anomalies_data = detect_anomalies(df, role_map)
    except Exception:
        pass

    forecast_summary = {}
    try:
        fc = forecast_sales(df, role_map, horizon_days=30, model_type="linear_regression")
        forecast_summary = fc.get("summary", {})
    except Exception:
        pass

    seg_summary = []
    try:
        seg = segment_customers(df, role_map)
        seg_summary = seg.get("segments", [])
    except Exception:
        pass

    return {
        "kpis": overview["kpis"],
        "summary_stats": overview["summary_stats"],
        "date_range": overview["date_range"],
        "top_products": products["top_products"],
        "worst_products": products["worst_products"],
        "top_customers": customers["top_customers"],
        "regions": regions,
        "categories": categories,
        "monthly_trend": monthly[-12:],
        "anomalies": anomalies_data["anomalies"][:5],
        "total_anomalies": anomalies_data["total_anomalies"],
        "forecast_30d": forecast_summary,
        "segments": seg_summary,
    }


def _build_rule_based_insights(ctx: Dict[str, Any]) -> Dict[str, Any]:
    kpis = ctx["kpis"]
    rev = kpis["total_revenue"]
    profit = kpis["total_profit"]
    aov = kpis["average_order_value"]
    top_prods = ctx["top_products"]
    worst_prods = ctx["worst_products"]
    regions = ctx["regions"]
    top_custs = ctx["top_customers"]
    anomalies = ctx["anomalies"]
    fc = ctx.get("forecast_30d", {})
    segments = ctx.get("segments", [])

    insights: List[Dict[str, Any]] = []
    recommendations: List[str] = []

    rev_chg = rev.get("change_percent")
    if rev_chg is not None:
        direction = "increased" if rev_chg >= 0 else "decreased"
        insights.append({
            "category": "Revenue Trend",
            "severity": "positive" if rev_chg >= 0 else "warning",
            "title": f"Revenue {direction} by {abs(rev_chg):.1f}%",
            "detail": (
                f"Total revenue reached {rev['formatted_value']}, reflecting a {rev_chg:+.1f}% change "
                f"compared with the earlier half of the dataset timeline."
            ),
        })
    else:
        insights.append({
            "category": "Revenue Overview",
            "severity": "info",
            "title": f"Total Revenue: {rev['formatted_value']}",
            "detail": f"Dataset captures {ctx['summary_stats']['row_count']:,} records with an average order value of {aov['formatted_value']}.",
        })

    if top_prods:
        best = top_prods[0]
        share = (best["revenue"] / max(rev["value"], 1.0)) * 100.0
        insights.append({
            "category": "Product Performance",
            "severity": "positive",
            "title": f"Top Product: {best['name']}",
            "detail": f"{best['name']} generated ${best['revenue']:,.2f} ({share:.1f}% of total revenue) with a {best['profit_margin']:.1f}% profit margin.",
        })
        recommendations.append(f"Double down on inventory and marketing for {best['name']}, your highest-contributing revenue driver.")

    if worst_prods and len(top_prods) > 1:
        weakest = worst_prods[0]
        if weakest["name"] != top_prods[0]["name"]:
            insights.append({
                "category": "Underperforming Product",
                "severity": "warning",
                "title": f"Lowest Performer: {weakest['name']}",
                "detail": f"{weakest['name']} contributed ${weakest['revenue']:,.2f} across {weakest['orders']} orders.",
            })
            recommendations.append(f"Review pricing, bundling, or promotional positioning for {weakest['name']} to lift unit velocity.")

    if regions:
        best_reg = regions[0]
        insights.append({
            "category": "Regional Performance",
            "severity": "info",
            "title": f"Leading Region: {best_reg['name']}",
            "detail": f"{best_reg['name']} accounts for {best_reg['share_percent']:.1f}% of revenue (${best_reg['revenue']:,.2f}).",
        })
        if len(regions) > 1:
            lagging = regions[-1]
            recommendations.append(
                f"Run a targeted regional campaign in {lagging['name']} (currently {lagging['share_percent']:.1f}% share) to diversify revenue."
            )

    if top_custs:
        vip_cust = top_custs[0]
        insights.append({
            "category": "Customer Value",
            "severity": "positive",
            "title": f"Top Account: {vip_cust['customer_id']}",
            "detail": f"{vip_cust['customer_id']} spent ${vip_cust['revenue']:,.2f} across {vip_cust['orders']} orders (AOV ${vip_cust['avg_order_value']:,.2f}).",
        })

    if anomalies:
        top_anom = anomalies[0]
        insights.append({
            "category": "Anomaly Alert",
            "severity": "warning",
            "title": f"{top_anom['severity']} Severity Anomaly on {top_anom['date']}",
            "detail": top_anom["explanation"],
        })
        recommendations.append(f"Audit operational events around {top_anom['date']} to understand the {top_anom['deviation_percent']:+.1f}% revenue deviation.")

    if fc:
        insights.append({
            "category": "Sales Forecast",
            "severity": "info",
            "title": "30-Day Revenue Projection",
            "detail": (
                f"Projected next 30-day revenue is ${fc.get('projected_total_revenue', 0):,.2f} "
                f"({fc.get('expected_change_percent', 0):+.1f}% vs. recent 30 days)."
            ),
        })

    if segments:
        at_risk_segs = [s for s in segments if "At-Risk" in s["segment"] or "Lost" in s["segment"]]
        if at_risk_segs:
            cnt = sum(s["customer_count"] for s in at_risk_segs)
            recommendations.append(f"Launch an automated win-back campaign targeting {cnt} At-Risk/Lost customers with personalized incentives.")

    exec_parts = [f"Business generated {rev['formatted_value']} in revenue and {profit['formatted_value']} in profit."]
    if top_prods:
        exec_parts.append(f"{top_prods[0]['name']} led product sales.")
    if regions:
        exec_parts.append(f"{regions[0]['name']} was the strongest region.")
    if rev_chg is not None:
        exec_parts.append(f"Period-over-period revenue shifted by {rev_chg:+.1f}%.")

    return {
        "provider": "Rule-Based Analytics Engine",
        "executive_summary": " ".join(exec_parts),
        "insights": insights,
        "recommendations": recommendations[:5],
    }


def _call_configured_llm(system_prompt: str, user_prompt: str) -> Optional[str]:
    provider = settings.LLM_PROVIDER.lower().strip()
    api_key = settings.LLM_API_KEY.strip()
    if not api_key or provider in ("", "none"):
        return None

    try:
        with httpx.Client(timeout=25.0) as client:
            if provider == "openai":
                base_url = settings.LLM_BASE_URL.strip() or "https://api.openai.com/v1"
                resp = client.post(
                    f"{base_url.rstrip('/')}/chat/completions",
                    headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
                    json={
                        "model": settings.LLM_MODEL or "gpt-4o-mini",
                        "messages": [
                            {"role": "system", "content": system_prompt},
                            {"role": "user", "content": user_prompt},
                        ],
                        "temperature": 0.2,
                    },
                )
                resp.raise_for_status()
                return resp.json()["choices"][0]["message"]["content"]

            if provider == "anthropic":
                resp = client.post(
                    "https://api.anthropic.com/v1/messages",
                    headers={
                        "x-api-key": api_key,
                        "anthropic-version": "2023-06-01",
                        "Content-Type": "application/json",
                    },
                    json={
                        "model": settings.LLM_MODEL or "claude-3-5-haiku-latest",
                        "max_tokens": 900,
                        "system": system_prompt,
                        "messages": [{"role": "user", "content": user_prompt}],
                    },
                )
                resp.raise_for_status()
                return resp.json()["content"][0]["text"]

            if provider == "gemini":
                model = settings.LLM_MODEL or "gemini-2.0-flash"
                resp = client.post(
                    f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}",
                    headers={"Content-Type": "application/json"},
                    json={
                        "contents": [{"parts": [{"text": f"{system_prompt}\n\n{user_prompt}"}]}],
                    },
                )
                resp.raise_for_status()
                return resp.json()["candidates"][0]["content"]["parts"][0]["text"]
    except Exception as exc:
        logger.warning(f"LLM API call failed ({provider}), falling back to rule-based engine: {exc}")
    return None


def generate_business_insights(df: pd.DataFrame, role_map: Dict[str, str]) -> Dict[str, Any]:
    ctx = compute_grounded_context(df, role_map)
    fallback = _build_rule_based_insights(ctx)

    llm_raw = _call_configured_llm(
        system_prompt=(
            "You are InsightAI, a senior business intelligence analyst. "
            "Use ONLY the exact JSON metrics provided. Never invent numbers. "
            "Return valid JSON with keys: executive_summary (string), recommendations (list of 4 strings)."
        ),
        user_prompt=f"Analyze these verified business metrics:\n{json.dumps(ctx, default=str)}",
    )
    if llm_raw:
        try:
            cleaned = llm_raw.strip()
            if cleaned.startswith("```"):
                cleaned = cleaned.split("\n", 1)[-1].rsplit("```", 1)[0]
            parsed = json.loads(cleaned)
            fallback["provider"] = f"LLM ({settings.LLM_PROVIDER})"
            if isinstance(parsed.get("executive_summary"), str):
                fallback["executive_summary"] = parsed["executive_summary"]
            if isinstance(parsed.get("recommendations"), list) and parsed["recommendations"]:
                fallback["recommendations"] = [str(r) for r in parsed["recommendations"][:5]]
        except Exception:
            fallback["provider"] = f"LLM ({settings.LLM_PROVIDER}) + Grounded Insights"
            fallback["executive_summary"] = llm_raw[:600]

    fallback["grounded_metrics"] = {
        "kpis": ctx["kpis"],
        "date_range": ctx["date_range"],
        "top_product": ctx["top_products"][0]["name"] if ctx["top_products"] else None,
        "top_region": ctx["regions"][0]["name"] if ctx["regions"] else None,
        "total_anomalies": ctx["total_anomalies"],
    }
    return fallback


def answer_analytics_question(df: pd.DataFrame, role_map: Dict[str, str], question: str) -> Dict[str, Any]:
    """Safe analytics-query layer: routes intents to verified Python calculations (no arbitrary SQL/Python eval)."""
    q = question.lower().strip()
    ctx = compute_grounded_context(df, role_map)
    kpis = ctx["kpis"]
    data_points = None
    chart_type = None
    chart_title = None
    intent = "general_overview"
    metrics_used: Dict[str, Any] = {}

    if any(w in q for w in ("forecast", "predict", "next month", "future", "projection")):
        intent = "sales_forecast"
        try:
            fc = forecast_sales(df, role_map, horizon_days=30, model_type="xgboost")
            s = fc["summary"]
            answer = (
                f"Based on {fc['model_metrics']['historical_days']} days of historical data using "
                f"{fc['model_type'].replace('_', ' ').title()}, projected revenue for the next 30 days is "
                f"**${s['projected_total_revenue']:,.2f}** (averaging **${s['projected_daily_avg']:,.2f}/day**, "
                f"a {s['expected_change_percent']:+.1f}% shift vs. the prior 30 days). "
                f"Note: forecasts are statistical estimates dependent on historical data stability."
            )
            data_points = [{"date": r["date"], "value": r["predicted"]} for r in fc["forecast"]]
            chart_type = "line"
            chart_title = "30-Day Sales Forecast"
            metrics_used = s
        except Exception as exc:
            answer = f"I could not compute a forecast for this dataset: {exc}"

    elif any(w in q for w in ("product", "item", "best selling", "highest profit", "worst")):
        intent = "product_performance"
        top = ctx["top_products"]
        if top:
            by_profit = sorted(top, key=lambda x: x["profit"], reverse=True)
            best_rev = top[0]
            best_prof = by_profit[0]
            answer = (
                f"**{best_rev['name']}** generated the highest revenue at **${best_rev['revenue']:,.2f}** "
                f"({best_rev['orders']} orders). "
                f"On profit, **{best_prof['name']}** led with **${best_prof['profit']:,.2f}** "
                f"({best_prof['profit_margin']:.1f}% margin)."
            )
            data_points = [{"name": p["name"], "revenue": p["revenue"], "profit": p["profit"]} for p in top]
            chart_type = "bar"
            chart_title = "Top Products (Revenue & Profit)"
            metrics_used = {"top_product": best_rev, "highest_profit_product": best_prof}
        else:
            answer = "This dataset does not contain a mapped Product column."

    elif any(w in q for w in ("month", "trend", "over time", "decrease", "increase", "growth", "why did")):
        intent = "revenue_trend"
        monthly = ctx["monthly_trend"]
        rev_kpi = kpis["total_revenue"]
        chg = rev_kpi.get("change_percent")
        trend_phrase = f"{chg:+.1f}% period-over-period" if chg is not None else "steady across available dates"
        anom_note = ""
        if ctx["anomalies"]:
            a = ctx["anomalies"][0]
            anom_note = f" Notably, a {a['severity'].lower()}-severity anomaly occurred on {a['date']} ({a['deviation_percent']:+.1f}% vs. expected)."
        answer = (
            f"Total revenue is **{rev_kpi['formatted_value']}** ({trend_phrase}), with **{kpis['total_profit']['formatted_value']}** in profit.{anom_note}"
        )
        if monthly:
            data_points = [{"date": m["date"], "revenue": m["revenue"], "profit": m["profit"]} for m in monthly]
            chart_type = "line"
            chart_title = "Monthly Revenue & Profit Trend"
        metrics_used = {"total_revenue": rev_kpi["value"], "change_percent": chg}

    elif any(w in q for w in ("customer", "target", "segment", "vip", "churn", "retention")):
        intent = "customer_targeting"
        segs = ctx["segments"]
        top_custs = ctx["top_customers"]
        if segs:
            vip = next((s for s in segs if "VIP" in s["segment"]), segs[0])
            at_risk = next((s for s in segs if "At-Risk" in s["segment"]), None)
            answer = (
                f"Focus retention on **{vip['segment']}** ({vip['customer_count']} customers generating **${vip['total_revenue']:,.2f}**)"
            )
            if at_risk:
                answer += (
                    f" and target **{at_risk['customer_count']} At-Risk Customers** (avg recency {at_risk['avg_recency_days']} days) "
                    f"with win-back incentives."
                )
            data_points = [{"name": s["segment"], "customers": s["customer_count"], "revenue": s["total_revenue"]} for s in segs]
            chart_type = "bar"
            chart_title = "Customer Segments by Revenue"
            metrics_used = {"segments": len(segs), "top_customers": top_custs[:3]}
        elif top_custs:
            answer = f"Your highest-value customer is **{top_custs[0]['customer_id']}** with **${top_custs[0]['revenue']:,.2f}** across {top_custs[0]['orders']} orders."
        else:
            answer = "No Customer column is mapped in this dataset."

    elif any(w in q for w in ("region", "country", "territory", "market", "location")):
        intent = "regional_breakdown"
        regs = ctx["regions"]
        if regs:
            answer = (
                f"**{regs[0]['name']}** is your top region with **${regs[0]['revenue']:,.2f}** "
                f"({regs[0]['share_percent']:.1f}% of revenue)."
            )
            data_points = [{"name": r["name"], "revenue": r["revenue"]} for r in regs]
            chart_type = "bar"
            chart_title = "Revenue by Region"
            metrics_used = {"regions": regs}
        else:
            answer = "No Region column is mapped in this dataset."

    elif any(w in q for w in ("risk", "anomal", "unusual", "issue", "problem", "drop")):
        intent = "risk_and_anomalies"
        anoms = ctx["anomalies"]
        if anoms:
            top_a = anoms[0]
            answer = (
                f"Detected **{ctx['total_anomalies']} anomalous days/events**. "
                f"The most significant was on **{top_a['date']}** ({top_a['severity']} severity): {top_a['explanation']}"
            )
            metrics_used = {"anomalies": anoms[:3]}
        else:
            answer = "No major statistical revenue anomalies were flagged in the current dataset."

    else:
        rev = kpis["total_revenue"]
        prof = kpis["total_profit"]
        orders = kpis["total_orders"]
        aov = kpis["average_order_value"]
        answer = (
            f"Here is your dataset snapshot: **Total Revenue** is **{rev['formatted_value']}**, "
            f"**Total Profit** is **{prof['formatted_value']}**, across **{orders['formatted_value']} orders** "
            f"(Average Order Value: **{aov['formatted_value']}**)."
        )
        metrics_used = {
            "total_revenue": rev["value"],
            "total_profit": prof["value"],
            "total_orders": orders["value"],
            "aov": aov["value"],
        }

    # Optionally refine explanation phrasing with configured LLM using strictly calculated facts
    llm_refined = _call_configured_llm(
        system_prompt=(
            "You are Ask InsightAI. Rewrite the analytical answer concisely and clearly for an executive, "
            "preserving EVERY number verbatim without adding or inventing any statistics."
        ),
        user_prompt=f"User question: {question}\nVerified answer: {answer}\nVerified metrics: {json.dumps(metrics_used, default=str)}",
    )
    if llm_refined:
        answer = llm_refined.strip()

    return {
        "question": question,
        "answer": answer,
        "intent": intent,
        "data_points": data_points,
        "chart_type": chart_type,
        "chart_title": chart_title,
        "metrics_used": metrics_used,
    }
