import io
from datetime import datetime, timezone
from typing import Any, Dict, List
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import Image, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle
from app.analytics.engine import AnalyticsEngine
from app.ml.anomaly import detect_anomalies
from app.ml.forecasting import forecast_sales
from app.ml.segmentation import segment_customers
from app.services.llm_service import generate_business_insights


def _make_trend_chart(revenue_over_time: List[Dict[str, Any]]) -> io.BytesIO:
    fig, ax = plt.subplots(figsize=(6.8, 2.6), dpi=150)
    dates = [r["date"] for r in revenue_over_time[-45:]]
    revs = [r["revenue"] for r in revenue_over_time[-45:]]
    profs = [r["profit"] for r in revenue_over_time[-45:]]

    ax.plot(range(len(dates)), revs, color="#4F46E5", linewidth=2.0, label="Revenue")
    if any(p > 0 for p in profs):
        ax.plot(range(len(dates)), profs, color="#2563EB", linewidth=1.6, linestyle="--", label="Profit")

    step = max(1, len(dates) // 6)
    ax.set_xticks(range(0, len(dates), step))
    ax.set_xticklabels([dates[i] for i in range(0, len(dates), step)], rotation=20, fontsize=7)
    ax.set_title("Revenue & Profit Trend", fontsize=10, fontweight="bold", color="#1E293B")
    ax.grid(True, linestyle=":", alpha=0.5)
    ax.legend(fontsize=8)
    plt.tight_layout()

    buf = io.BytesIO()
    fig.savefig(buf, format="png")
    plt.close(fig)
    buf.seek(0)
    return buf


def _make_products_chart(top_products: List[Dict[str, Any]]) -> io.BytesIO:
    fig, ax = plt.subplots(figsize=(6.8, 2.5), dpi=150)
    items = top_products[:6][::-1]
    names = [p["name"][:22] for p in items]
    revs = [p["revenue"] for p in items]
    ax.barh(names, revs, color="#6366F1")
    ax.set_title("Top Products by Revenue", fontsize=10, fontweight="bold", color="#1E293B")
    ax.tick_params(axis="both", labelsize=8)
    ax.grid(True, axis="x", linestyle=":", alpha=0.5)
    plt.tight_layout()

    buf = io.BytesIO()
    fig.savefig(buf, format="png")
    plt.close(fig)
    buf.seek(0)
    return buf


def generate_pdf_report(
    dataset_name: str,
    df: pd.DataFrame,
    role_map: Dict[str, str],
    title: str,
) -> bytes:
    engine = AnalyticsEngine(df, role_map)
    overview = engine.compute_overview()
    products = engine.product_performance(limit=6)
    customers = engine.customer_analytics(limit=5)
    insights_data = generate_business_insights(df, role_map)

    forecast_data = None
    try:
        forecast_data = forecast_sales(df, role_map, horizon_days=30, model_type="xgboost")
    except Exception:
        pass

    seg_data = None
    try:
        seg_data = segment_customers(df, role_map)
    except Exception:
        pass

    anom_data = None
    try:
        anom_data = detect_anomalies(df, role_map)
    except Exception:
        pass

    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        rightMargin=0.65 * inch,
        leftMargin=0.65 * inch,
        topMargin=0.65 * inch,
        bottomMargin=0.65 * inch,
    )

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Heading1"],
        fontSize=20,
        textColor=colors.HexColor("#312E81"),
        spaceAfter=6,
    )
    subtitle_style = ParagraphStyle(
        "ReportSub",
        parent=styles["Normal"],
        fontSize=10,
        textColor=colors.HexColor("#64748B"),
        spaceAfter=14,
    )
    h2_style = ParagraphStyle(
        "SectionH2",
        parent=styles["Heading2"],
        fontSize=13,
        textColor=colors.HexColor("#4338CA"),
        spaceBefore=12,
        spaceAfter=6,
    )
    body_style = ParagraphStyle(
        "Body",
        parent=styles["Normal"],
        fontSize=9.5,
        leading=13.5,
        textColor=colors.HexColor("#1E293B"),
        spaceAfter=6,
    )

    elements: List[Any] = []
    generated_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    elements.append(Paragraph(f"InsightAI Executive Report: {title}", title_style))
    elements.append(
        Paragraph(
            f"Dataset: <b>{dataset_name}</b> | Records: <b>{len(df):,}</b> | Generated: {generated_at}",
            subtitle_style,
        )
    )

    # Executive Summary
    elements.append(Paragraph("1. Executive Summary", h2_style))
    elements.append(Paragraph(insights_data["executive_summary"], body_style))

    # KPI Table
    elements.append(Paragraph("2. Key Performance Indicators", h2_style))
    kpis = overview["kpis"]
    kpi_rows = [["Metric", "Value", "Period Change"]]
    for key in ("total_revenue", "total_profit", "total_orders", "average_order_value", "total_sales", "total_customers"):
        item = kpis[key]
        chg = f"{item['change_percent']:+.1f}%" if item.get("change_percent") is not None else "N/A"
        kpi_rows.append([item["label"], item["formatted_value"], chg])

    kpi_table = Table(kpi_rows, colWidths=[2.6 * inch, 2.2 * inch, 1.8 * inch])
    kpi_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#4338CA")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, -1), 9),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
                ("PADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )
    elements.append(kpi_table)
    elements.append(Spacer(1, 10))

    # Trend Chart
    if overview["revenue_over_time"]:
        elements.append(Paragraph("3. Revenue & Sales Trends", h2_style))
        trend_img = _make_trend_chart(overview["revenue_over_time"])
        elements.append(Image(trend_img, width=6.6 * inch, height=2.5 * inch))
        elements.append(Spacer(1, 8))

    # Product Performance
    if products["top_products"]:
        elements.append(Paragraph("4. Product Performance", h2_style))
        prod_img = _make_products_chart(products["top_products"])
        elements.append(Image(prod_img, width=6.6 * inch, height=2.4 * inch))
        elements.append(Spacer(1, 8))

    # Customer Analysis & Segmentation
    elements.append(Paragraph("5. Customer & Segmentation Analysis", h2_style))
    if seg_data and seg_data.get("segments"):
        seg_rows = [["Segment", "Customers", "Share", "Avg Order Value", "Total Revenue"]]
        for s in seg_data["segments"]:
            seg_rows.append(
                [
                    s["segment"],
                    str(s["customer_count"]),
                    f"{s['percentage']:.1f}%",
                    f"${s['avg_purchase_value']:,.2f}",
                    f"${s['total_revenue']:,.2f}",
                ]
            )
        seg_table = Table(seg_rows, colWidths=[1.7 * inch, 1.0 * inch, 0.9 * inch, 1.4 * inch, 1.6 * inch])
        seg_table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1E293B")),
                    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                    ("FONTSIZE", (0, 0), (-1, -1), 8.5),
                    ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
                    ("PADDING", (0, 0), (-1, -1), 5),
                ]
            )
        )
        elements.append(seg_table)
    elif customers.get("top_customers"):
        top_c = customers["top_customers"][0]
        elements.append(Paragraph(f"Top customer: {top_c['customer_id']} (${top_c['revenue']:,.2f} across {top_c['orders']} orders).", body_style))

    # Sales Forecasting
    if forecast_data:
        elements.append(Paragraph("6. 30-Day Sales Forecast", h2_style))
        s = forecast_data["summary"]
        elements.append(
            Paragraph(
                f"Projected 30-day revenue ({forecast_data['model_type']}): <b>${s['projected_total_revenue']:,.2f}</b> "
                f"(avg ${s['projected_daily_avg']:,.2f}/day, {s['expected_change_percent']:+.1f}% vs. recent baseline). "
                f"<i>{forecast_data['disclaimer']}</i>",
                body_style,
            )
        )

    # Anomalies
    if anom_data and anom_data.get("anomalies"):
        elements.append(Paragraph("7. Detected Anomalies", h2_style))
        for a in anom_data["anomalies"][:5]:
            elements.append(
                Paragraph(
                    f"• <b>[{a['severity']}] {a['date']}</b>: {a['explanation']}",
                    body_style,
                )
            )

    # Recommendations
    elements.append(Paragraph("8. AI-Generated Recommendations", h2_style))
    for rec in insights_data.get("recommendations", []):
        elements.append(Paragraph(f"• {rec}", body_style))

    doc.build(elements)
    buffer.seek(0)
    return buffer.read()
