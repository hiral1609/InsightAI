from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import Image, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "report_assets"
OUT_PDF = ROOT / "InsightAI_Synopsis.pdf"


def _draw_page_num(canvas, doc):
    canvas.saveState()
    canvas.setFont("Times-Roman", 10.5)
    canvas.setFillColor(colors.black)
    canvas.drawRightString(A4[0] - 1.0 * inch, 0.55 * inch, f"{doc.page}")
    canvas.restoreState()


def build_styles():
    base = getSampleStyleSheet()
    return {
        "InstTitle": ParagraphStyle("InstTitle", parent=base["Normal"], fontName="Times-Bold", fontSize=16, leading=21, alignment=TA_CENTER, textColor=colors.black, spaceAfter=4),
        "DeptTitle": ParagraphStyle("DeptTitle", parent=base["Normal"], fontName="Times-Bold", fontSize=14, leading=18, alignment=TA_CENTER, textColor=colors.black, spaceAfter=6),
        "SynLabel": ParagraphStyle("SynLabel", parent=base["Normal"], fontName="Times-Bold", fontSize=14, leading=18, alignment=TA_CENTER, textColor=colors.black, spaceAfter=4),
        "ProjTitle": ParagraphStyle("ProjTitle", parent=base["Normal"], fontName="Times-Bold", fontSize=16, leading=22, alignment=TA_CENTER, textColor=colors.black, spaceAfter=14),
        "MainHead": ParagraphStyle("MainHead", parent=base["Normal"], fontName="Times-Bold", fontSize=16, leading=22, alignment=TA_LEFT, textColor=colors.black, spaceBefore=14, spaceAfter=8),
        "SubHead": ParagraphStyle("SubHead", parent=base["Normal"], fontName="Times-Bold", fontSize=14, leading=20, alignment=TA_LEFT, textColor=colors.black, spaceBefore=10, spaceAfter=6),
        "Body": ParagraphStyle("Body", parent=base["Normal"], fontName="Times-Roman", fontSize=12, leading=18, alignment=TA_JUSTIFY, textColor=colors.black, spaceAfter=12),
        "Bullet": ParagraphStyle("Bullet", parent=base["Normal"], fontName="Times-Roman", fontSize=12, leading=18, alignment=TA_JUSTIFY, textColor=colors.black, leftIndent=22, firstLineIndent=-11, spaceAfter=8),
        "FigCaption": ParagraphStyle("FigCaption", parent=base["Normal"], fontName="Times-Bold", fontSize=11, leading=15, alignment=TA_CENTER, textColor=colors.black, spaceBefore=4, spaceAfter=12),
        "TblCaption": ParagraphStyle("TblCaption", parent=base["Normal"], fontName="Times-Bold", fontSize=11.5, leading=15, alignment=TA_CENTER, textColor=colors.black, spaceBefore=10, spaceAfter=6),
        "RefItem": ParagraphStyle("RefItem", parent=base["Normal"], fontName="Times-Roman", fontSize=11.5, leading=14.5, alignment=TA_LEFT, textColor=colors.black, leftIndent=24, firstLineIndent=-24, spaceAfter=6),
        "Cell": ParagraphStyle("Cell", parent=base["Normal"], fontName="Times-Roman", fontSize=10.5, leading=14, alignment=TA_LEFT, textColor=colors.black),
        "CellHead": ParagraphStyle("CellHead", parent=base["Normal"], fontName="Times-Bold", fontSize=10.5, leading=14, alignment=TA_CENTER, textColor=colors.black),
        "SigLeft": ParagraphStyle("SigLeft", parent=base["Normal"], fontName="Times-Roman", fontSize=12, leading=17, alignment=TA_LEFT, textColor=colors.black),
    }


def make_synopsis_table(rows, col_widths, styles):
    formatted = []
    for r_idx, row in enumerate(rows):
        st = styles["CellHead"] if r_idx == 0 else styles["Cell"]
        formatted.append([Paragraph(str(cell).replace("&", "&amp;"), st) for cell in row])
    tbl = Table(formatted, colWidths=col_widths, repeatRows=1)
    tbl.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.75, colors.black),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    return tbl


def add_figure(story, img_path: Path, caption: str, styles, width=5.75 * inch, height=3.00 * inch):
    if img_path.exists():
        im = Image(str(img_path), width=width, height=height, kind="proportional")
        im.hAlign = "CENTER"
        story.append(Spacer(1, 6))
        story.append(im)
        story.append(Paragraph(caption, styles["FigCaption"]))


def build_synopsis():
    styles = build_styles()
    # Strict Acropolis Synopsis Margins: Left 1.5 in, Right/Top/Bottom 1.0 in (printable width = 5.77 in)
    doc = SimpleDocTemplate(
        str(OUT_PDF),
        pagesize=A4,
        leftMargin=1.5 * inch,
        rightMargin=1.0 * inch,
        topMargin=1.0 * inch,
        bottomMargin=1.0 * inch,
    )
    W = doc.width  # ~5.77 inches
    story = []

    # ==================== HEADER BLOCK ====================
    logo = ASSETS / "acropolis_logo_p4.png"
    if logo.exists():
        im_logo = Image(str(logo), width=2.45 * inch, height=0.74 * inch, kind="proportional")
        im_logo.hAlign = "CENTER"
        story.append(im_logo)
        story.append(Spacer(1, 4))

    story.append(Paragraph("ACROPOLIS INSTITUTE OF TECHNOLOGY AND RESEARCH", styles["InstTitle"]))
    story.append(Paragraph("Department of Information Technology", styles["DeptTitle"]))
    story.append(Paragraph("Synopsis", styles["SynLabel"]))
    story.append(Paragraph("On", styles["SynLabel"]))
    story.append(Paragraph("InsightAI – AI-Powered Business Intelligence Platform", styles["ProjTitle"]))

    # ==================== 1. INTRODUCTION ====================
    story.append(Paragraph("1. INTRODUCTION", styles["MainHead"]))
    story.append(Paragraph("1.1 Problem Context", styles["SubHead"]))
    story.append(Paragraph(
        "Small and mid-sized enterprises (SMEs), direct-to-consumer e-commerce retailers, SaaS subscription companies, "
        "and regional distribution businesses generate dense daily transactional records across point-of-sale tools, "
        "invoicing exports, and customer relationship spreadsheets. In real-world operations, these CSV and Microsoft "
        "Excel workbooks rarely arrive clean: column headers vary arbitrarily across vendors, numeric sales fields mix "
        "currency symbols and thousand commas, duplicate invoice entries inflate totals, date formats shift across "
        "locales, and critical quantity or profit cells contain missing values. Operational teams without dedicated data "
        "engineers spend hours every week manually repairing spreadsheets before obtaining basic visibility into "
        "revenue trends, profit margins, regional performance, or high-value buyer retention.",
        styles["Body"],
    ))
    story.append(Paragraph("1.2 Motivation &amp; Need", styles["SubHead"]))
    story.append(Paragraph(
        "Current analytical alternatives fall short for agile growing businesses. Desktop spreadsheet formulas break "
        "across recurring uploads and offer no native gradient-boosted time-series forecasting, unsupervised customer "
        "segmentation, or multivariate outlier detection. Commercial enterprise BI platforms such as PowerBI and Tableau "
        "impose recurring per-seat subscription fees, steep modeling setup, and external Python scripting bridges for "
        "machine learning workflows. Meanwhile, pasting proprietary company ledgers directly into generic consumer AI "
        "chatbots compromises data privacy and introduces severe arithmetic hallucinations when language models estimate "
        "revenue sums or growth deltas without deterministic verification. Consequently, there is a pressing need for a "
        "unified, zero-license web platform that automates messy data cleaning, computes trustworthy KPIs, delivers "
        "predictive ML insights, answers natural-language questions strictly from verified metrics, and compiles "
        "executive PDF reports in seconds.",
        styles["Body"],
    ))

    # ==================== 2. LITERATURE SURVEY ====================
    story.append(Paragraph("2. LITERATURE SURVEY", styles["MainHead"]))
    story.append(Paragraph(
        "A focused survey across foundational machine learning research, statistical customer analytics, modern "
        "high-performance web architectures, and existing commercial BI tools informed the architectural choices behind "
        "InsightAI.",
        styles["Body"],
    ))
    story.append(Paragraph("2.1 Research Papers &amp; Algorithmic Foundations", styles["SubHead"]))
    for lit in [
        "<b>Gradient Boosted Decision Trees for Demand Forecasting:</b> Chen and Guestrin (2016) introduced XGBoost, a "
        "sparsity-aware, regularized tree-boosting algorithm capable of capturing non-linear interactions and seasonal "
        "lag patterns over tabular business time series with low inference latency.",
        "<b>Unsupervised Multivariate Anomaly Detection:</b> Liu, Ting, and Zhou (2008) proposed Isolation Forest, which "
        "isolates extreme observations via random recursive feature partitioning in linear time complexity without requiring "
        "costly distance matrices or labeled anomaly training sets.",
        "<b>Customer Value Modeling &amp; K-Means RFM Clustering:</b> Hughes (1994) established Recency, Frequency, and "
        "Monetary (RFM) scoring as a core direct-marketing heuristic; combined with Z-score feature scaling and Scikit-learn "
        "K-Means clustering (Pedregosa et al., 2011), continuous purchase logs partition cleanly into actionable cohorts.",
        "<b>Vectorized Tabular Preprocessing:</b> McKinney (2010) formalized Pandas DataFrames as high-throughput in-memory "
        "structures for cleaning heterogeneous CSV/Excel columns, handling missing observations, and resampling time indices.",
    ]:
        story.append(Paragraph("&bull; " + lit, styles["Bullet"]))

    story.append(Paragraph("2.2 Existing Products &amp; Current Technologies", styles["SubHead"]))
    story.append(Paragraph(
        "Existing market solutions reveal clear capability gaps summarized in <b>TABLE 1</b>. Manual spreadsheet pipelines "
        "lack automation; PowerBI and Tableau require paid licensing and separate Python/R bridges for predictive ML; "
        "ungrounded LLM wrappers risk hallucinated financials. In contrast, modern asynchronous Python backends "
        "(FastAPI + Pydantic v2 + SQLAlchemy 2.0) paired with reactive Single-Page Applications (React 18 + TypeScript + "
        "Recharts) enable sub-second API orchestration, strict JWT multi-tenant security, Docker container portability, "
        "and deterministic aggregation-grounded intelligence.",
        styles["Body"],
    ))
    story.append(Paragraph("TABLE 1. COMPARATIVE LITERATURE &amp; PLATFORM EVALUATION", styles["TblCaption"]))
    lit_rows = [
        ["Evaluation Dimension", "Excel / Spreadsheets", "PowerBI / Tableau", "Generic LLM Chat", "InsightAI Platform"],
        ["Dirty CSV Auto-Clean", "Manual cleanup", "Manual PowerQuery", "Prompt brittle", "Deterministic Pandas cleaner"],
        ["Role Auto-Mapping", "None", "Manual schema setup", "Unreliable guessing", "9-role heuristic + override"],
        ["Sales Forecasting", "Linear trendline only", "Paid Python/R add-on", "No true training", "4 ML models + 90% CI bounds"],
        ["RFM & Anomalies", "Complex macros", "Requires custom script", "Cannot cluster", "K-Means (k=5) + Isolation Forest"],
        ["Numeric Grounding", "Exact but static", "Exact SQL/DAX", "Hallucination risk", "Pandas-grounded Ask AI + PDF"],
    ]
    story.append(make_synopsis_table(lit_rows, [1.25 * inch, 1.05 * inch, 1.15 * inch, 1.08 * inch, 1.24 * inch], styles))

    # ==================== 3. PROBLEM STATEMENT ====================
    story.append(Paragraph("3. PROBLEM STATEMENT", styles["MainHead"]))
    story.append(Paragraph(
        "Small and mid-sized enterprises struggle to convert raw, inconsistently formatted sales spreadsheets (.csv, .xls, "
        ".xlsx up to 50 MB) into reliable forward-looking decisions without dedicated data teams or costly enterprise BI "
        "licenses. Manual data cleaning creates silent errors across duplicate rows, currency strings, and missing quantities, "
        "while sending private spreadsheets to ungrounded language models introduces severe numerical hallucination risks. "
        "The objective problem is to design and deploy a secure, multi-tenant full-stack web platform that automatically "
        "cleans raw business datasets to above 98% structural completeness, infers semantic column roles, computes six "
        "interactive KPIs in under 100 ms, executes multi-model ML forecasting, K-Means RFM clustering, and Isolation Forest "
        "anomaly detection in under 1 second, answers natural-language queries with zero numeric fabrication, and exports "
        "executive PDF briefings directly in the browser.",
        styles["Body"],
    ))

    # ==================== 4. PROPOSED SOLUTION OVERVIEW ====================
    story.append(Paragraph("4. PROPOSED SOLUTION OVERVIEW", styles["MainHead"]))
    story.append(Paragraph(
        "<b>InsightAI</b> implements an integrated, five-stage browser-accessible Business Intelligence architecture "
        "combining a React 18 TypeScript SPA frontend with a containerized FastAPI, PostgreSQL, Pandas, Scikit-learn, "
        "XGBoost, Celery, and ReportLab backend. Every authenticated user receives an encrypted multi-tenant workspace "
        "enforced via Passlib bcrypt hashing and HS256 JWT bearer verification, plus a one-click 1,503-row demo dataset "
        "($2.35M revenue, 52.09% profit margin) for instant evaluation.",
        styles["Body"],
    ))
    for stg in [
        "<b>Stage 1 – Ingestion &amp; Validation:</b> Multipart uploads verify file extensions (.csv, .xls, .xlsx), enforce "
        "the 50 MB limit, sanitize filenames to prevent directory traversal, and persist immutable copies via StorageService.",
        "<b>Stage 2 – Deterministic Data Hygiene &amp; Role Inference:</b> DataProcessor normalizes headers, drops exact "
        "duplicates, scrubs currency punctuation, coerces dates, imputes numeric nulls by column median, logs an auditable "
        "quality score, and maps columns to nine roles (order_id, date, customer, product, category, region, quantity, "
        "revenue, profit) with interactive user overrides.",
        "<b>Stage 3 – Real-Time AnalyticsEngine:</b> Filters active records across date range, category, and region slices "
        "to compute Total Revenue, Units Sold, Total Profit, Orders, Average Order Value, Active Customers, and period-over-period growth.",
        "<b>Stage 4 – Predictive Machine Learning Suite:</b> Executes three coordinated tracks depicted in <b>Fig.1</b>: "
        "(a) 7/30/90-day forecasting across XGBoost, Random Forest, Linear Regression, and Moving Average with 90% empirical "
        "bounds; (b) K-Means RFM clustering (k=5: VIP, Loyal, Potential, At-Risk, Lost); and (c) Isolation Forest + Z-score anomaly detection.",
        "<b>Stage 5 – Grounded Ask InsightAI &amp; ReportLab PDFs:</b> Ask InsightAI computes verified Pandas metrics via "
        "<i>compute_grounded_context()</i> before formulating answers and inline charts, while ReportService compiles high-DPI Matplotlib briefings.",
    ]:
        story.append(Paragraph("&bull; " + stg, styles["Bullet"]))

    add_figure(story, ASSETS / "fig_ml_pipeline.png", "Fig.1. Proposed Multi-Track Machine Learning Feature Engineering & Inference Pipeline.", styles)

    # ==================== 5. OBJECTIVES ====================
    story.append(Paragraph("5. OBJECTIVES", styles["MainHead"]))
    story.append(Paragraph(
        "The design and engineering implementation of InsightAI target five measurable objectives:",
        styles["Body"],
    ))
    for obj in [
        "<b>Objective 1 – Automated Dirty-Data Cleaning (&lt;50 ms on SME Files):</b> Automatically deduplicate rows, clean "
        "currency strings, impute missing entries, achieve high completeness scores, and auto-detect nine business column roles.",
        "<b>Objective 2 – Sub-Second Interactive Multi-Dimensional KPIs:</b> Render six executive KPI cards and daily, "
        "monthly, and yearly Recharts visualizations with instant category, region, and custom date filtering.",
        "<b>Objective 3 – Multi-Model ML Forecasting, RFM &amp; Anomaly Surveillance:</b> Deliver selectable XGBoost, Random "
        "Forest, Linear Regression, and Moving Average forecasts, 5-tier K-Means RFM customer segments, and Isolation Forest anomaly alerts.",
        "<b>Objective 4 – Zero-Hallucination Grounded Conversational Analytics &amp; PDFs:</b> Answer natural-language "
        "queries strictly from computed DataFrame aggregations and automate one-click ReportLab executive PDF exports.",
        "<b>Objective 5 – Automated QA &amp; Cloud-Native Production Deployment:</b> Verify reliability through automated Pytest "
        "and Vitest test suites, containerize with Docker Compose, and host cleanly across Vercel and Render.",
    ]:
        story.append(Paragraph("&bull; " + obj, styles["Bullet"]))

    # ==================== 6. CONTRIBUTIONS ====================
    story.append(Paragraph("6. CONTRIBUTIONS", styles["MainHead"]))
    story.append(Paragraph(
        "This project introduces five practical engineering contributions that distinguish InsightAI from conventional BI "
        "tools and thin AI wrappers:",
        styles["Body"],
    ))
    for con in [
        "<b>Aggregation-First Anti-Hallucination Grounding:</b> Instead of transmitting raw spreadsheet rows to an LLM, "
        "InsightAI deterministically computes exact Pandas totals, category shares, and RFM summaries before narrative synthesis, ensuring numerical fidelity.",
        "<b>Zero-Schema-Config Heuristic Role Mapping:</b> Eliminates rigid CSV column templates by inferring nine canonical "
        "business roles automatically while preserving interactive manual column mapping overrides.",
        "<b>Multi-Model Forecast Sensitivity Comparison:</b> Exposes four distinct estimators (XGBoost, Random Forest, Linear "
        "Regression, Moving Average) with MAE/RMSE/MAPE metrics and 90% residual intervals inside one interface.",
        "<b>Proactive Cloud Cold-Start Mitigation &amp; Bundle Splitting:</b> Combines React.lazy() route splitting with "
        "non-blocking /health warmup pings (useBackendWarmup) to improve perceived latency on hibernated cloud containers.",
        "<b>End-to-End Boardroom Automation:</b> Integrates dirty-data remediation, ML predictions, conversational Q&amp;A, "
        "and Matplotlib + ReportLab PDF generation inside a zero-license SaaS codebase.",
    ]:
        story.append(Paragraph("&bull; " + con, styles["Bullet"]))

    # ==================== 6. THEORETICAL ANALYSIS ====================
    story.append(Paragraph("7. THEORETICAL ANALYSIS", styles["MainHead"]))
    story.append(Paragraph("7.1 Block Diagram", styles["SubHead"]))
    story.append(Paragraph(
        "The end-to-end operational flow of InsightAI is modeled in <b>Fig.2</b>. Raw CSV/XLS/XLSX files enter through "
        "authenticated multipart ingestion, pass through deterministic DataProcessor cleaning and 9-role heuristic mapping, "
        "populate AnalyticsEngine KPIs alongside three parallel ML inference engines (Forecasting, K-Means RFM clustering, and "
        "Isolation Forest anomaly detection), and surface in interactive Recharts dashboards, Ask InsightAI chat, and ReportLab PDF briefings.",
        styles["Body"],
    ))
    add_figure(story, ASSETS / "fig1_block_diagram.png", "Fig.2. End-to-End System Flow Block Diagram of InsightAI.", styles)

    story.append(Paragraph("7.2 Hardware/Software Designing", styles["SubHead"]))
    story.append(Paragraph(
        "System architecture separates browser rendering, API gateway routing, Python analytics/ML inference, and relational "
        "persistence across four decoupled layers illustrated in <b>Fig.3</b>. The relational entity model storing users, "
        "datasets, detected column metadata, cached analytics JSON, and generated PDF reports is depicted in <b>Fig.4</b>.",
        styles["Body"],
    ))
    add_figure(story, ASSETS / "fig3_architecture.png", "Fig.3. Four-Tier Technical Architecture of InsightAI.", styles)
    add_figure(story, ASSETS / "fig7_er.png", "Fig.4. Entity-Relationship (E-R) Schema Diagram of InsightAI Database.", styles)
    story.append(Paragraph(
        "The hardware environment required for both development/container orchestration and lightweight end-user browser access "
        "is summarized in <b>TABLE 2</b>, followed by the open-source backend, ML, and frontend stack in <b>TABLE 3</b>.",
        styles["Body"],
    ))

    story.append(Paragraph("TABLE 2. HARDWARE REQUIREMENTS", styles["TblCaption"]))
    hw_rows = [
        ["Component", "Developer Environment", "End-User Requirement"],
        ["Processor", "Multi-core CPU (Intel i5 / Ryzen 5 or higher)", "Modern desktop, laptop, or mobile CPU"],
        ["Memory (RAM)", "8 GB minimum (16 GB recommended for Docker)", "2 GB or higher (browser SPA)"],
        ["Storage", "10 GB free disk space (venvs, Docker images)", "Cloud-hosted; local space for CSV/PDF only"],
        ["Network", "Broadband internet for builds & cloud push", "Standard Wi-Fi / 4G / 5G internet"],
    ]
    story.append(make_synopsis_table(hw_rows, [1.35 * inch, 2.21 * inch, 2.21 * inch], styles))
    story.append(Spacer(1, 6))

    story.append(Paragraph("TABLE 3. SOFTWARE REQUIREMENTS", styles["TblCaption"]))
    sw_rows = [
        ["Layer / Role", "Selected Technologies & Versions"],
        ["Frontend SPA & Charts", "React 18, TypeScript, Vite 6, Tailwind CSS, Recharts, Axios"],
        ["Backend & Security", "Python 3.12+, FastAPI 0.115, Pydantic v2, Uvicorn, Passlib (Bcrypt), HS256 JWT"],
        ["Database & Storage", "PostgreSQL 16 (SQLite dev fallback), SQLAlchemy 2.0, Alembic, Local Disk / Boto3 S3"],
        ["Data Science & ML", "Pandas 2.2, NumPy 2.2, Scikit-learn 1.6 (K-Means, Isolation Forest, RF), XGBoost 2.1, SciPy"],
        ["PDF, Workers & QA", "ReportLab 4.2, Matplotlib 3.10, Celery 5.4, Redis 7, Pytest 8.3, Vitest 2.1, Ruff"],
        ["DevOps & Cloud Hosting", "Docker, Docker Compose, GitHub Actions CI/CD, Vercel (Frontend), Render (Backend)"],
    ]
    story.append(make_synopsis_table(sw_rows, [1.65 * inch, 4.12 * inch], styles))

    # ==================== 7. APPLICATIONS ====================
    story.append(Paragraph("8. APPLICATIONS", styles["MainHead"]))
    story.append(Paragraph(
        "The modular role-inference engine and zero-setup analytics workspace enable direct deployment across multiple business sectors:",
        styles["Body"],
    ))
    for app in [
        "<b>E-Commerce &amp; D2C Retailers:</b> Clean multi-channel order exports automatically, track unit margins, identify "
        "top-performing SKUs, segment high-spending VIP cohorts, and forecast peak seasonal inventory demand.",
        "<b>SaaS &amp; Subscription Platforms:</b> Monitor recurring billing trends, detect unexpected revenue churn or sudden "
        "daily billing anomalies via Isolation Forest, and trigger win-back campaigns for At-Risk customer accounts.",
        "<b>Regional Retail Chains &amp; Distributors:</b> Filter revenue and order cadence across geographic regions and product "
        "categories while exporting standardized PDF performance summaries for management meetings.",
        "<b>Finance &amp; Operations Teams:</b> Interrogate historical revenue drivers in plain English via grounded Ask InsightAI "
        "without writing database queries or risking generative numeric errors.",
    ]:
        story.append(Paragraph("&bull; " + app, styles["Bullet"]))

    # ==================== 8. REFERENCES (ALPHABETICAL, SINGLE SPACING, LEFT JUSTIFIED) ====================
    story.append(Paragraph("9. REFERENCES", styles["MainHead"]))
    refs = [
        "[1] T. Chen and C. Guestrin, \"XGBoost: A Scalable Tree Boosting System,\" in Proc. 22nd ACM SIGKDD Int. Conf. Knowledge Discovery and Data Mining, San Francisco, CA, USA, 2016, pp. 785–794.",
        "[2] A. M. Hughes, Strategic Database Marketing: The Masterplan for Starting and Managing a Profitable, Customer-Based Marketing Program, 1st ed. New York, NY: McGraw-Hill, 1994.",
        "[3] F. T. Liu, K. M. Ting, and Z.-H. Zhou, \"Isolation Forest,\" in Proc. 8th IEEE Int. Conf. Data Mining (ICDM), Pisa, Italy, 2008, pp. 413–422.",
        "[4] W. McKinney, \"Data Structures for Statistical Computing in Python,\" in Proc. 9th Python in Science Conf. (SciPy), Austin, TX, USA, 2010, pp. 56–61.",
        "[5] F. Pedregosa, G. Varoquaux, A. Gramfort, V. Michel, B. Thirion, O. Grisel, et al., \"Scikit-learn: Machine Learning in Python,\" Journal of Machine Learning Research (JMLR), vol. 12, pp. 2825–2830, Oct. 2011.",
        "[6] S. Ramírez. (2024). FastAPI: Modern, High-Performance Web Framework for Building APIs with Python [Online]. Available: https://fastapi.tiangolo.com",
        "[7] React Team. (2024). React 18 Official Documentation [Online]. Available: https://react.dev",
        "[8] ReportLab Inc. (2024). ReportLab PDF Generation Library User Guide (Version 4.2) [Online]. Available: https://docs.reportlab.com",
    ]
    for r in refs:
        story.append(Paragraph(r, styles["RefItem"]))

    # ==================== LINKS & SIGNATURES ====================
    story.append(Spacer(1, 10))
    story.append(Paragraph("<b>Project GitHub Repository Link:</b> https://github.com/hiral1609/InsightAI", styles["Body"]))
    story.append(Paragraph("<b>Live Deployed Web App:</b> https://insight-ai-opal-five.vercel.app", styles["Body"]))
    story.append(Spacer(1, 14))

    sig_tbl = Table(
        [[
            Paragraph(
                "<b>Guided By:</b><br/>Prof. Ankita Agrawal<br/><br/>"
                "<b>External Guide:</b><br/>Mr. Naman Jagtap<br/><br/>"
                "<b>Project Incharge:</b><br/>_______________________",
                styles["SigLeft"],
            ),
            Paragraph(
                "<b>Group Members:</b><br/>"
                "Arham Mehta (0827IT231031)<br/>"
                "Divyanshu Patil (0827IT231044)<br/>"
                "Hariom Patidar (0827IT231049)<br/>"
                "Hiral Shah (0827IT231056)",
                styles["SigLeft"],
            ),
        ]],
        colWidths=[2.88 * inch, 2.89 * inch],
    )
    sig_tbl.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP")]))
    story.append(sig_tbl)

    doc.build(story, onFirstPage=_draw_page_num, onLaterPages=_draw_page_num)
    print("Generated Synopsis PDF:", OUT_PDF)


if __name__ == "__main__":
    build_synopsis()
