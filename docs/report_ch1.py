from pathlib import Path
from reportlab.lib.units import inch
from reportlab.platypus import Image, PageBreak, Paragraph, Spacer
from report_data import COMPARISON_TABLE

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "report_assets"


def add_figure(story, img_path: Path, caption: str, styles, width=6.2 * inch, height=3.45 * inch):
    if img_path.exists():
        img = Image(str(img_path), width=width, height=height, kind="proportional")
        img.hAlign = "CENTER"
        story.append(Spacer(1, 8))
        story.append(img)
        story.append(Paragraph(caption, styles["Caption"]))


def append_ch1(story, styles, make_table, next_template):
    story.append(next_template("Body"))
    story.append(PageBreak())
    story.append(Paragraph("Chapter 1: INTRODUCTION", styles["ChapterTitle"]))
    story.append(Paragraph(
        "The discipline of Business Intelligence (BI) has evolved rapidly from static, retrospective spreadsheet summaries "
        "to interactive, predictive decision-support platforms. Organizations of every scale—ranging from early-stage "
        "e-commerce startups to mid-market SaaS providers—collect rich transactional data covering sales, revenue, profit "
        "margins, product catalogs, regional distribution, and customer order histories. Despite the abundance of raw data "
        "stored in CSV and Excel files, extracting timely, trustworthy intelligence remains a bottleneck for teams lacking "
        "dedicated data engineers or expensive enterprise BI licenses.",
        styles["Body"],
    ))
    story.append(Paragraph(
        "<b>InsightAI – AI-Powered Business Intelligence Platform</b> is engineered to bridge this gap through a unified, "
        "cloud-ready web application. By combining automated data validation and cleaning, dynamic multi-dimensional KPI "
        "dashboards, machine learning sales forecasting, K-Means RFM customer segmentation, Isolation Forest anomaly "
        "detection, grounded conversational analytics (<b>Ask InsightAI</b>), and executive PDF reporting into one cohesive "
        "platform, InsightAI empowers decision-makers to transform raw spreadsheets into verified strategic actions within seconds.",
        styles["Body"],
    ))

    story.append(Paragraph("1.1 Rationale", styles["SectionHeading"]))
    story.append(Paragraph(
        "The motivation for building InsightAI stems from four practical challenges observed in real-world business analytics:",
        styles["Body"],
    ))
    for b in [
        "<b>Eliminating Manual Spreadsheet Preparation:</b> Analysts spend a disproportionate share of time normalizing currency strings (such as '$1,250.00'), removing duplicate entries, imputing missing values, and mapping inconsistent header names before any chart can be plotted. Automating this pipeline accelerates time-to-insight dramatically.",
        "<b>Democratizing Predictive Machine Learning:</b> While traditional dashboards only report what already happened, business leaders need forward-looking sales projections, automated customer cohort discovery, and early warning signals for unexpected revenue drops.",
        "<b>Ensuring Zero-Hallucination AI Insights:</b> Generic generative AI chatbots frequently fabricate statistics when given raw questions. InsightAI enforces a strict deterministic architecture: all numbers are computed in Python (Pandas, NumPy, Scikit-learn, XGBoost) prior to natural-language explanation.",
        "<b>Portability &amp; Cost Accessibility:</b> Built entirely on open-source Python and TypeScript technologies with Docker support, InsightAI eliminates steep per-seat enterprise BI licensing costs while remaining deployable on free or low-cost cloud tiers.",
    ]:
        story.append(Paragraph(f"• {b}", styles["Bullet"]))

    story.append(Paragraph("1.2 Existing System", styles["SectionHeading"]))
    story.append(Paragraph(
        "Currently, small and medium businesses rely on either manual spreadsheet tools (Microsoft Excel, Google Sheets) "
        "or heavyweight enterprise BI platforms (PowerBI, Tableau). Spreadsheet workflows require manual formula authoring, "
        "lack automated machine learning forecasting or clustering, and break easily when column names change across exports. "
        "Conversely, enterprise BI platforms impose steep learning curves, require separate ETL pipelines or Python/R scripting "
        "bridges for XGBoost and Isolation Forest models, and incur recurring per-user subscription fees.",
        styles["Body"],
    ))
    story.append(Paragraph("TABLE I COMPARISON OF EXISTING BI APPROACHES VS. INSIGHTAI", styles["TableLabel"]))
    story.append(make_table(COMPARISON_TABLE, [1.55 * inch, 1.55 * inch, 1.65 * inch, 1.75 * inch], styles))

    story.append(PageBreak())
    story.append(Paragraph("1.3 Problem Formulation", styles["SectionHeading"]))
    story.append(Paragraph("The central engineering problem addressed by this project is formulated across four interconnected dimensions:", styles["Body"]))
    for i, p_txt in enumerate([
        "<b>Heterogeneous Schema Ingestion:</b> Uploaded business files use varied naming conventions (e.g., 'total_amount' vs. 'revenue', 'transaction_date' vs. 'order_date') and contain dirty records such as currency formatting, nulls, and duplicates.",
        "<b>Unified Analytical &amp; ML Computation:</b> Providing descriptive KPIs alongside predictive sales forecasting, unsupervised customer clustering, and anomaly detection within one consistent data pipeline.",
        "<b>Safe Natural-Language Querying:</b> Enabling plain-English analytics questions ('Which product generated the highest profit?') without exposing the database or host OS to arbitrary SQL or Python execution vulnerabilities.",
        "<b>Secure Multi-Tenant Persistence &amp; Export:</b> Isolating user datasets via authentication and ownership verification while supporting downloadable board-ready PDF executive summaries.",
    ], start=1):
        story.append(Paragraph(f"{i}. {p_txt}", styles["Bullet"]))

    story.append(Paragraph("1.4 Proposed System", styles["SectionHeading"]))
    story.append(Paragraph(
        "The proposed InsightAI platform implements a five-stage automated pipeline. First, the Ingestion Layer validates "
        "CSV, XLS, and XLSX uploads up to 50 MB. Second, the Auto-Cleaning &amp; Role Detection Layer standardizes data types, "
        "removes duplicates, imputes missing values, generates a completeness quality report, and assigns semantic business "
        "roles. Third, the Analytics Engine computes dynamic KPIs and filtered multi-dimensional aggregations. Fourth, the ML "
        "Suite executes time-series forecasting, RFM K-Means clustering, and Isolation Forest anomaly checks. Finally, the "
        "Presentation &amp; Reporting Layer renders interactive Recharts dashboards, grounded Ask InsightAI answers, and "
        "downloadable ReportLab PDF reports.",
        styles["Body"],
    ))
    add_figure(story, ASSETS / "fig1_block_diagram.png", "Fig. 1. Block Diagram of InsightAI End-to-End Pipeline", styles)

    story.append(Paragraph("1.5 Objectives", styles["SectionHeading"]))
    for obj in [
        "Design and implement a secure FastAPI REST backend with bcrypt password hashing, JWT authentication, and CORS/rate-limit middleware.",
        "Build an intelligent Pandas/NumPy data processor supporting CSV/XLS/XLSX files, quality scoring, and manual schema mapping overrides.",
        "Deliver an interactive React + TypeScript + Recharts dashboard displaying 6 live KPI cards and 6 dynamic visualizations with multi-criteria filters.",
        "Implement 7/30/90-day sales forecasting using Moving Average, Linear Regression, Random Forest, and XGBoost with validation error metrics.",
        "Implement RFM-based K-Means customer segmentation (VIP, Loyal, Potential, At-Risk, Lost) and Isolation Forest anomaly detection.",
        "Create grounded AI insights and the Ask InsightAI chatbot with an offline-capable rule-based fallback engine.",
        "Provide executive PDF report generation, dataset history management, Docker Compose orchestration, CI/CD, and cloud deployment.",
    ]:
        story.append(Paragraph(f"• {obj}", styles["Bullet"]))

    story.append(Paragraph("1.6 Contribution of the Project", styles["SectionHeading"]))
    story.append(Paragraph("1.6.1 Market Potential", styles["SubHeading"]))
    story.append(Paragraph("InsightAI targets D2C retail merchants, B2B SaaS startups, independent financial analysts, and academic institutions requiring enterprise-grade predictive analytics without enterprise overhead.", styles["Body"]))
    story.append(Paragraph("1.6.2 Innovativeness", styles["SubHeading"]))
    story.append(Paragraph("InsightAI pairs deterministic statistical calculation with an intent-routed safe query layer and optional LLM narrative refinement, ensuring 100% numeric traceability.", styles["Body"]))
    story.append(Paragraph("1.6.3 Usefulness", styles["SubHeading"]))
    story.append(Paragraph("Reduces weekly business review preparation from hours of manual spreadsheet pivoting to a single upload and PDF export.", styles["Body"]))
    story.append(Paragraph("1.7 Report Organization", styles["SectionHeading"]))
    story.append(Paragraph(
        "Chapter 2 covers Requirement Engineering; Chapter 3 details System Analysis, Architecture, UML Diagrams, and PostgreSQL Schema; "
        "Chapter 4 covers Implementation Algorithms and Testing; Chapter 5 presents Results, Live UI Snapshots, and ML Outputs; "
        "and Chapter 6 concludes with Future Scope, References, and Appendices A–D.",
        styles["Body"],
    ))
