from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    HRFlowable, Image, KeepTogether, PageBreak, Paragraph,
    SimpleDocTemplate, Spacer, Table, TableStyle,
)

from report_data import ENV_CONFIG, DATASET_TABLE

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "report_assets"
SHOTS = ROOT / "screenshots"
OUT_PDF = ROOT / "InsightAI_User_Manual.pdf"

NAVY = colors.HexColor("#1E1B4B")
INDIGO = colors.HexColor("#4338CA")
SLATE = colors.HexColor("#334155")
LIGHT_BG = colors.HexColor("#F8FAFC")
CODE_BG = colors.HexColor("#F1F5F9")
BORDER = colors.HexColor("#CBD5E1")
ACCENT_BG = colors.HexColor("#EEF2FF")


def build_styles():
    base = getSampleStyleSheet()
    return {
        "CoverTitle": ParagraphStyle(
            "CoverTitle", parent=base["Normal"], fontName="Helvetica-Bold",
            fontSize=24, leading=30, alignment=TA_CENTER, textColor=NAVY, spaceAfter=10,
        ),
        "CoverSub": ParagraphStyle(
            "CoverSub", parent=base["Normal"], fontName="Helvetica",
            fontSize=13, leading=18, alignment=TA_CENTER, textColor=SLATE, spaceAfter=8,
        ),
        "CoverMeta": ParagraphStyle(
            "CoverMeta", parent=base["Normal"], fontName="Helvetica",
            fontSize=10.5, leading=15, alignment=TA_CENTER, textColor=SLATE,
        ),
        "H1": ParagraphStyle(
            "H1", parent=base["Normal"], fontName="Helvetica-Bold",
            fontSize=15, leading=20, alignment=TA_LEFT, textColor=NAVY,
            spaceBefore=12, spaceAfter=6, keepWithNext=True,
        ),
        "H2": ParagraphStyle(
            "H2", parent=base["Normal"], fontName="Helvetica-Bold",
            fontSize=12.5, leading=17, alignment=TA_LEFT, textColor=INDIGO,
            spaceBefore=10, spaceAfter=4, keepWithNext=True,
        ),
        "Body": ParagraphStyle(
            "Body", parent=base["Normal"], fontName="Helvetica",
            fontSize=10.5, leading=15.5, alignment=TA_JUSTIFY, textColor=colors.HexColor("#0F172A"),
            spaceAfter=8,
        ),
        "Step": ParagraphStyle(
            "Step", parent=base["Normal"], fontName="Helvetica",
            fontSize=10.5, leading=15, alignment=TA_LEFT, leftIndent=14, firstLineIndent=-10,
            textColor=colors.HexColor("#0F172A"), spaceAfter=5,
        ),
        "Code": ParagraphStyle(
            "Code", parent=base["Normal"], fontName="Courier",
            fontSize=9.2, leading=13, alignment=TA_LEFT, textColor=colors.HexColor("#0F172A"),
        ),
        "Tip": ParagraphStyle(
            "Tip", parent=base["Normal"], fontName="Helvetica",
            fontSize=10.0, leading=14.5, alignment=TA_LEFT, textColor=NAVY,
        ),
        "Caption": ParagraphStyle(
            "Caption", parent=base["Normal"], fontName="Helvetica-Oblique",
            fontSize=9.5, leading=13, alignment=TA_CENTER, textColor=SLATE, spaceAfter=10,
        ),
        "TblHdr": ParagraphStyle(
            "TblHdr", parent=base["Normal"], fontName="Helvetica-Bold",
            fontSize=9.5, leading=12.5, alignment=TA_LEFT, textColor=colors.white,
        ),
        "TblCell": ParagraphStyle(
            "TblCell", parent=base["Normal"], fontName="Helvetica",
            fontSize=9.0, leading=12.5, alignment=TA_LEFT, textColor=colors.HexColor("#0F172A"),
        ),
    }


def _esc(txt: str) -> str:
    return str(txt).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def make_table(rows, col_widths, styles, pad_y=5.0):
    data = []
    for r_idx, row in enumerate(rows):
        st = styles["TblHdr"] if r_idx == 0 else styles["TblCell"]
        data.append([Paragraph(_esc(c), st) for c in row])
    t = Table(data, colWidths=col_widths, repeatRows=1)
    t.hAlign = "CENTER"
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT_BG]),
        ("GRID", (0, 0), (-1, -1), 0.6, BORDER),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), pad_y),
        ("BOTTOMPADDING", (0, 0), (-1, -1), pad_y),
    ]))
    return t


def code_block(lines, styles, width=6.45 * inch):
    txt = "<br/>".join(_esc(l) for l in lines)
    t = Table([[Paragraph(txt, styles["Code"])]], colWidths=[width])
    t.hAlign = "CENTER"
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), CODE_BG),
        ("BOX", (0, 0), (-1, -1), 0.8, BORDER),
        ("LINEBEFORE", (0, 0), (0, -1), 3.0, INDIGO),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    return t


def callout_box(text, styles, width=6.45 * inch):
    t = Table([[Paragraph(text, styles["Tip"])]], colWidths=[width])
    t.hAlign = "CENTER"
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), ACCENT_BG),
        ("BOX", (0, 0), (-1, -1), 0.7, INDIGO),
        ("LINEBEFORE", (0, 0), (0, -1), 3.5, INDIGO),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    return t


def add_img(story, path: Path, caption: str, styles, w=6.35 * inch, h=3.45 * inch):
    if path.exists():
        im = Image(str(path), width=w, height=h, kind="proportional")
        im.hAlign = "CENTER"
        story.append(KeepTogether([
            Spacer(1, 0.06 * inch),
            im,
            Spacer(1, 0.04 * inch),
            Paragraph(caption, styles["Caption"]),
        ]))


def _header_footer(canvas, doc):
    if doc.page == 1:
        return
    canvas.saveState()
    w, h = A4
    canvas.setStrokeColor(BORDER)
    canvas.setLineWidth(0.6)
    canvas.line(doc.leftMargin, h - 0.65 * inch, w - doc.rightMargin, h - 0.65 * inch)
    canvas.line(doc.leftMargin, 0.65 * inch, w - doc.rightMargin, 0.65 * inch)
    canvas.setFont("Helvetica-Bold", 8.5)
    canvas.setFillColor(NAVY)
    canvas.drawString(doc.leftMargin, h - 0.54 * inch, "InsightAI – User Manual & Installation Guide")
    canvas.setFont("Helvetica", 8.5)
    canvas.setFillColor(SLATE)
    canvas.drawRightString(w - doc.rightMargin, h - 0.54 * inch, "Department of IT | AITR Indore")
    canvas.drawString(doc.leftMargin, 0.45 * inch, "https://insight-ai-opal-five.vercel.app")
    canvas.drawRightString(w - doc.rightMargin, 0.45 * inch, f"Page {doc.page}")
    canvas.restoreState()


def build_manual():
    styles = build_styles()
    doc = SimpleDocTemplate(
        str(OUT_PDF), pagesize=A4,
        leftMargin=0.9 * inch, rightMargin=0.9 * inch,
        topMargin=0.85 * inch, bottomMargin=0.85 * inch,
    )
    W = 6.45 * inch
    story = []

    # ==================== COVER PAGE ====================
    story.append(Spacer(1, 0.35 * inch))
    logo = ASSETS / "acropolis_logo_p1.png"
    if logo.exists():
        im = Image(str(logo), width=2.8 * inch, height=0.85 * inch, kind="proportional")
        im.hAlign = "CENTER"
        story.append(im)
        story.append(Spacer(1, 0.25 * inch))

    story.append(Paragraph("USER MANUAL &amp; INSTALLATION GUIDE", ParagraphStyle(
        "Tag", fontName="Helvetica-Bold", fontSize=11, alignment=TA_CENTER, textColor=INDIGO, spaceAfter=8
    )))
    story.append(Paragraph("InsightAI – AI-Powered Business Intelligence Platform", styles["CoverTitle"]))
    story.append(Paragraph(
        "Step-by-Step Guide to Local Setup, Docker Deployment, Data Hygiene, Executive KPIs, "
        "Sales Forecasting, RFM Segmentation, Anomaly Detection, Ask InsightAI &amp; PDF Reporting",
        styles["CoverSub"],
    ))
    story.append(Spacer(1, 0.25 * inch))
    add_img(story, SHOTS / "landing-hero.jpg", "InsightAI Web Application — Public Landing Workspace", styles, w=6.1 * inch, h=3.2 * inch)
    story.append(Spacer(1, 0.2 * inch))

    meta = [
        ["Platform Links & Team Information", "Verified Details"],
        ["Live Web Application (Vercel)", "https://insight-ai-opal-five.vercel.app"],
        ["Backend Swagger API Docs (Render)", "https://insightai-backend-xcbq.onrender.com/docs"],
        ["Source Repository (GitHub)", "https://github.com/hiral1609/InsightAI"],
        ["Project Guides", "Prof. Ankita Agrawal (Internal) | Mr. Naman Jagtap (External)"],
        ["Prepared By (Department of IT)", "Arham Mehta, Divyanshu Patil, Hariom Patidar, Hiral Shah"],
    ]
    story.append(make_table(meta, [2.3 * inch, 4.15 * inch], styles, pad_y=5.5))

    # ==================== SECTION 1 & 2 ====================
    story.append(PageBreak())
    story.append(Paragraph("1. Introduction &amp; Manual Contents", styles["H1"]))
    story.append(Paragraph(
        "InsightAI is a full-stack predictive Business Intelligence platform designed for small and mid-sized enterprises, "
        "analysts, and academic evaluators. Without requiring manual SQL scripting or paid BI licenses, users can upload CSV "
        "or Excel sales workbooks, clean corrupted rows automatically, inspect live KPIs, forecast future sales across "
        "multiple machine learning algorithms, cluster customer value tiers (RFM), flag anomalies, query a grounded "
        "conversational assistant, and export executive PDF briefings.",
        styles["Body"],
    ))
    toc_rows = [
        ["Section", "Topic Covered", "Target Audience"],
        ["Section 1–2", "Prerequisites, Cloud Access, Local Setup & Docker Compose", "Developers & Evaluators"],
        ["Section 3", "Signing In, Creating Accounts & 1-Click Demo Mode", "All Users"],
        ["Section 4", "Uploading CSV/XLSX Files, Cleaning & Manual Schema Mapping", "Data Operators & Analysts"],
        ["Section 5", "Exploring the Executive Analytics Dashboard & Multi-Filters", "Business Decision Makers"],
        ["Section 6", "Predictive Suite: Sales Forecasting, RFM Clustering & Anomalies", "Analysts & Managers"],
        ["Section 7", "Ask InsightAI Grounded Q&A & Executive PDF Report Export", "Executives & Stakeholders"],
        ["Section 8", "API Reference Endpoints & Troubleshooting Guide", "Administrators & Evaluators"],
    ]
    story.append(make_table(toc_rows, [1.05 * inch, 3.80 * inch, 1.60 * inch], styles))

    story.append(Paragraph("2. Installation &amp; Quick Start Setup", styles["H1"]))
    story.append(Paragraph("2.1 Option A — Instant Cloud Access (Zero Installation)", styles["H2"]))
    story.append(Paragraph(
        "1. Open a modern Chromium, Firefox, Edge, or Safari browser and navigate to <b>https://insight-ai-opal-five.vercel.app</b>.",
        styles["Step"],
    ))
    story.append(Paragraph(
        "2. Click <b>Sign In</b> or <b>Explore Demo</b>, then select <b>1-Click Demo Workspace (No Setup Needed)</b> to provision the "
        "preloaded 1,503-row Superstore retail benchmark workspace automatically.",
        styles["Step"],
    ))
    story.append(callout_box(
        "<b>Cold-Start Note:</b> The hosted Render free-tier backend hibernates after 15 minutes of inactivity. "
        "The initial login or demo launch automatically pings <i>/health</i> and may take ~20–40 seconds to wake up.",
        styles,
    ))
    story.append(Spacer(1, 0.08 * inch))

    story.append(Paragraph("2.2 Option B — Local Development Setup (Python + Node.js)", styles["H2"]))
    story.append(Paragraph(
        "Prerequisites: <b>Python 3.11+</b>, <b>Node.js 18+</b>, and <b>Git</b>. By default, local backend execution uses SQLite "
        "and synchronous eager task processing so no external database or Redis daemon is required for development testing.",
        styles["Body"],
    ))
    story.append(code_block([
        "# 1. Clone the repository & set up Python virtual environment",
        "git clone https://github.com/hiral1609/InsightAI.git",
        "cd InsightAI/backend",
        "python -m venv .venv",
        ".venv\\Scripts\\activate        # Windows (macOS/Linux: source .venv/bin/activate)",
        "pip install -r requirements.txt",
        "copy ..\\.env.example .env       # Optional; defaults to local SQLite",
        "uvicorn app.main:app --reload --port 8000",
        "",
        "# 2. In a second terminal, start the React + Vite frontend",
        "cd InsightAI/frontend",
        "npm install",
        "npm run dev",
        "# Visit http://localhost:5173 (Swagger API docs: http://localhost:8000/docs)",
    ], styles))
    story.append(Spacer(1, 0.08 * inch))

    story.append(Paragraph("2.3 Option C — Full Production Stack via Docker Compose", styles["H2"]))
    story.append(Paragraph(
        "To start PostgreSQL 16, Redis 7, FastAPI/Uvicorn backend, Celery async worker, and Nginx static frontend in isolated containers:",
        styles["Body"],
    ))
    story.append(code_block([
        "cd InsightAI",
        "cp .env.example .env",
        "docker compose up -d --build",
        "# Frontend UI: http://localhost:3000  |  Swagger API Docs: http://localhost:8000/docs",
    ], styles))
    story.append(Spacer(1, 0.08 * inch))

    story.append(Paragraph("2.4 Running Automated Verification Tests", styles["H2"]))
    story.append(code_block([
        "cd InsightAI/backend && pytest -v              # Runs 7/7 backend unit & E2E tests",
        "cd InsightAI/frontend && npm test && npm run build  # Runs 4/4 Vitest specs & Vite build",
    ], styles))
    story.append(Spacer(1, 0.1 * inch))

    story.append(Paragraph("2.5 Key Runtime Environment Variables (.env)", styles["H2"]))
    story.append(make_table(ENV_CONFIG, [1.75 * inch, 1.75 * inch, 2.95 * inch], styles, pad_y=4.2))

    # ==================== SECTION 3 & 4 ====================
    story.append(PageBreak())
    story.append(Paragraph("3. Account Registration, Login &amp; 1-Click Demo Mode", styles["H1"]))
    story.append(Paragraph(
        "All uploaded business datasets are isolated strictly per authenticated tenant using bcrypt password hashing and HS256 JWT "
        "bearer tokens. New evaluators can either register a private workspace or enter Guest Demo Mode in one click.",
        styles["Body"],
    ))
    add_img(story, ASSETS / "auth-ui.jpg", "Figure 3.1: Split-Screen Login, Registration & 1-Click Demo Workspace Portal", styles)
    for stp in [
        "<b>1. Register a New Account:</b> Open <i>/auth</i>, switch to <b>Create Account</b>, enter Full Name, Email, Company (optional), and Password, then submit.",
        "<b>2. Sign In:</b> Existing users authenticate with email and password; the browser caches the JWT securely and attaches it to all Axios API calls.",
        "<b>3. 1-Click Demo Workspace:</b> Click <b>1-Click Demo Workspace</b> to call <i>POST /api/datasets/demo</i>, seeding <b>retail_sales_demo.csv</b> (1,503 rows) and navigating straight to the live Executive Dashboard.",
    ]:
        story.append(Paragraph(stp, styles["Step"]))

    story.append(Paragraph("4. Uploading, Cleaning &amp; Schema Role Mapping", styles["H1"]))
    story.append(Paragraph(
        "InsightAI accepts arbitrary CSV, XLS, and XLSX exports (up to <b>50 MB</b>) via drag-and-drop at <i>/upload</i> without "
        "requiring fixed column names prior to ingestion.",
        styles["Body"],
    ))
    story.append(Paragraph("4.1 Built-in Sample Datasets Included in Repository", styles["H2"]))
    story.append(make_table(DATASET_TABLE, [1.45 * inch, 1.05 * inch, 1.50 * inch, 2.45 * inch], styles, pad_y=4.5))
    story.append(Spacer(1, 0.08 * inch))

    story.append(Paragraph("4.2 Step-by-Step Upload &amp; Role Override Workflow", styles["H2"]))
    for stp in [
        "<b>Step 1 — Upload File:</b> Navigate to <b>Upload Dataset</b> (<i>/upload</i>), drag any CSV/XLS/XLSX file into the drop zone, or choose a built-in sample dataset.",
        "<b>Step 2 — Inspect Data Quality Report:</b> DataProcessor automatically normalizes headers, strips currency symbols ($, EUR, INR, commas), drops exact duplicates, imputes missing values, and calculates a Data Quality Score (e.g., 99.11% on messy retail data).",
        "<b>Step 3 — Verify 9 Semantic Column Roles:</b> Review auto-detected roles across <i>date, revenue, profit, cost, quantity, category, product, customer, region</i> inside <b>Datasets</b> (<i>/datasets</i>).",
        "<b>Step 4 — Override Schema Mapping (Optional):</b> If a custom column name (e.g., <i>amt_net</i>) was misclassified, reassign its semantic role dropdown and click <b>Save &amp; Reanalyze</b> to trigger immediate recalculation.",
    ]:
        story.append(Paragraph(stp, styles["Step"]))

    # ==================== SECTION 5 & 6 ====================
    story.append(PageBreak())
    story.append(Paragraph("5. Exploring the Executive Analytics Dashboard", styles["H1"]))
    story.append(Paragraph(
        "Selecting an active dataset unlocks the interactive Executive Dashboard (<i>/dashboard</i>), displaying six high-level KPI cards "
        "paired with interactive Recharts visualizations.",
        styles["Body"],
    ))
    add_img(story, SHOTS / "executive-dashboard.jpg", "Figure 5.1: Executive Analytics Dashboard ($2.35M Revenue, 52.09% Profit Margin on Demo Data)", styles)
    for stp in [
        "<b>1. Active Dataset Selector:</b> Switch seamlessly between your uploaded spreadsheets and the demo dataset from the top navigation selector.",
        "<b>2. Executive KPI Cards:</b> Inspect Total Revenue, Total Sales, Total Profit, Total Orders, Average Order Value (AOV), and Total Customers alongside period-over-period % deltas.",
        "<b>3. Interactive Filters &amp; Granularity:</b> Filter live charts by Start/End Date Range, Product Category, and Region, and toggle series aggregation between Daily, Monthly, and Yearly granularity.",
    ]:
        story.append(Paragraph(stp, styles["Step"]))

    story.append(PageBreak())
    story.append(Paragraph("6. Predictive Machine Learning Suite", styles["H1"]))
    story.append(Paragraph("6.1 Sales Forecasting (/forecasting)", styles["H2"]))
    story.append(Paragraph(
        "1. Open <b>Forecasting</b> from the left sidebar.<br/>"
        "2. Choose a forward horizon (<b>7</b>, <b>30</b>, or <b>90 days</b>) and select a forecasting estimator: <b>XGBoost</b>, "
        "<b>Random Forest</b>, <b>Linear Regression</b>, or <b>Moving Average</b>.<br/>"
        "3. Click <b>Run Forecast</b> to view chronological 80/20 holdout accuracy metrics (<b>MAE, RMSE, MAPE</b>) and shaded 90% confidence intervals.",
        styles["Step"],
    ))
    add_img(story, ASSETS / "fig12_forecast_results.png", "Figure 6.1: 30-Day Revenue Forecast with 90% Prediction Intervals", styles, w=5.6 * inch, h=2.65 * inch)

    story.append(Paragraph("6.2 RFM Customer Segmentation (/segmentation)", styles["H2"]))
    story.append(Paragraph(
        "Open <b>Segmentation</b> and click <b>Run Segmentation</b> to compute per-customer Recency, Frequency, and Monetary metrics, "
        "standardize features, and partition buyers via K-Means clustering (<i>k = 5</i>) into <i>VIP, Loyal, Potential, At-Risk, and Lost</i> tiers.",
        styles["Body"],
    ))
    add_img(story, ASSETS / "segmentation-ui.jpg", "Figure 6.2: RFM Customer Segmentation Breakdown & Interactive K-Means Scatter Plot", styles, w=5.6 * inch, h=2.60 * inch)

    story.append(Paragraph("6.3 Revenue Anomaly Detection (/anomalies)", styles["H2"]))
    story.append(Paragraph(
        "Open <b>Anomalies</b> and execute <b>Detect Anomalies</b> to combine Isolation Forest scoring with statistical Z-score and "
        "IQR cross-checks, surfacing exact anomaly dates, percentage deviations, severity levels, and plain-English driver explanations.",
        styles["Body"],
    ))
    add_img(story, ASSETS / "fig13_anomaly_results.png", "Figure 6.3: Revenue Anomaly Detection Timeline with Severity Highlights", styles, w=5.6 * inch, h=2.60 * inch)

    # ==================== SECTION 7 & 8 ====================
    story.append(Paragraph("7. Ask InsightAI &amp; Executive PDF Reports", styles["H1"]))
    story.append(Paragraph("7.1 Grounded Conversational Analytics (/chat)", styles["H2"]))
    story.append(Paragraph(
        "Navigate to <b>Ask InsightAI</b> to ask business questions in plain English—such as <i>\"Which product generated the highest "
        "revenue?\"</i>, <i>\"What is my overall profit margin?\"</i>, or <i>\"Which customer segment contributes the most revenue?\"</i>. "
        "Before synthesizing text, InsightAI evaluates deterministic Pandas summary statistics so answers never fabricate numbers. "
        "If no external API key (OpenAI/Anthropic/Gemini) is configured (<i>LLM_PROVIDER=none</i>), the built-in grounded rule-based engine "
        "responds immediately at zero external API cost.",
        styles["Body"],
    ))

    story.append(Paragraph("7.2 Generating &amp; Downloading PDF Briefings (/reports)", styles["H2"]))
    for stp in [
        "1. Navigate to <b>Reports</b> (<i>/reports</i>) and ensure your desired dataset is selected.",
        "2. Click <b>Generate Executive PDF Report</b> to run <i>POST /api/reports/{id}</i>.",
        "3. Once generated, click <b>Download PDF</b> (<i>GET /api/reports/{id}/download</i>) to save a formatted multi-page report complete with KPI summaries, Matplotlib trend figures, RFM breakdown, and strategic insights.",
    ]:
        story.append(Paragraph(stp, styles["Step"]))

    story.append(Paragraph("8. Key API Endpoints &amp; Troubleshooting Guide", styles["H1"]))
    story.append(Paragraph("8.1 Core REST Endpoint Reference (Swagger UI at /docs)", styles["H2"]))
    api_short = [
        ["Endpoint", "Auth", "Action"],
        ["POST /api/auth/register & /login", "Public", "Create user account or issue JWT bearer token"],
        ["POST /api/datasets/demo", "JWT", "Load built-in 1,503-row Superstore retail demo workspace"],
        ["POST /api/datasets/upload", "JWT", "Upload CSV/XLS/XLSX, clean rows & detect 9 semantic roles"],
        ["GET /api/analytics/{id}/overview", "JWT", "Compute 6 KPIs & chart series with date/category/region filters"],
        ["POST /api/forecast/{id}", "JWT", "Run 7/30/90-day forecast (XGBoost / RF / LR / Moving Avg)"],
        ["POST /api/segmentation/{id}", "JWT", "Execute K-Means RFM customer clustering"],
        ["POST /api/anomalies/{id}", "JWT", "Run Isolation Forest + Z-score revenue anomaly detection"],
        ["POST /api/chat/{id} & /reports/{id}", "JWT", "Query grounded Ask InsightAI or export Executive PDF briefing"],
    ]
    story.append(make_table(api_short, [2.15 * inch, 0.70 * inch, 3.60 * inch], styles, pad_y=4.2))
    story.append(Spacer(1, 0.1 * inch))

    story.append(Paragraph("8.2 Common Issues &amp; Troubleshooting Matrix", styles["H2"]))
    trouble = [
        ["Symptom / Error", "Root Cause", "Recommended Resolution"],
        ["First login/demo takes 20–40 seconds on cloud URL", "Render free-tier instance hibernated after 15 min idle.", "Wait ~30s for /health wakeup banner to turn green; subsequent requests are sub-second."],
        ["HTTP 400 Invalid File Type or Upload Rejected", "File extension not CSV/XLS/XLSX or exceeds 50 MB.", "Export workbook as standard .csv or .xlsx under 50 MB and re-upload."],
        ["Forecasting button disabled or warns insufficient data", "Uploaded CSV contains fewer than ~14 distinct daily dates.", "Upload a multi-week dataset or test using the 180-day retail_sales_demo.csv."],
        ["KPIs show $0 or wrong currency metrics", "Non-standard header name (e.g., val_tot) missed auto-role.", "Open Datasets -> Schema Mapping, assign 'revenue'/'date' manually, and click Reanalyze."],
        ["HTTP 401 Unauthorized after idle period", "Signed JWT session expired or browser storage cleared.", "Click Sign In or re-run 1-Click Demo to obtain a fresh access token."],
        ["Local backend fails on PostgreSQL connection", "PostgreSQL service not started locally.", "Omit DATABASE_URL in backend/.env to use automatic SQLite fallback, or run Docker Compose."],
    ]
    story.append(make_table(trouble, [1.85 * inch, 1.95 * inch, 2.65 * inch], styles, pad_y=4.5))

    doc.build(story, onFirstPage=_header_footer, onLaterPages=_header_footer)
    print(f"Generated standalone user manual: {OUT_PDF}")


if __name__ == "__main__":
    build_manual()
