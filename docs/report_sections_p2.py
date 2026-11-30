from pathlib import Path
from reportlab.lib.units import inch
from reportlab.platypus import Image, PageBreak, Paragraph, Spacer
from report_data import (
    ENV_CONFIG, GIT_HISTORY, INTEGRATION_TESTS, LOG_BOOK, RFM_DEMO_TABLE,
    TECH_JUSTIFICATION, UNIT_TESTS, USER_MANUAL,
)

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "report_assets"
SHOTS = ROOT / "screenshots"


def add_figure(story, img_path: Path, caption: str, styles, width=6.2 * inch, height=3.3 * inch):
    if img_path.exists():
        img = Image(str(img_path), width=width, height=height, kind="proportional")
        img.hAlign = "CENTER"
        story.append(Spacer(1, 8))
        story.append(img)
        story.append(Paragraph(caption, styles["Caption"]))


def append_part2(story, styles, make_table):
    # ==================== CHAPTER 4 ====================
    story.append(PageBreak())
    story.append(Paragraph("Chapter 4: IMPLEMENTATION &amp; TESTING", styles["ChapterTitle"]))
    story.append(Paragraph(
        "InsightAI was implemented using an <b>Iterative and Incremental Phased Methodology</b> across seven structured "
        "engineering phases: (1) Foundation &amp; JWT Auth, (2) Dataset Upload &amp; Cleaning, (3) Analytics Engine &amp; "
        "Dashboard, (4) ML Forecasting/Segmentation/Anomalies, (5) Grounded AI Insights &amp; Ask InsightAI, (6) PDF "
        "Report Generation, and (7) Docker, CI/CD, Testing &amp; Cloud Deployment.",
        styles["Body"],
    ))

    story.append(Paragraph("4.1 Proposed Algorithms", styles["SectionHeading"]))

    story.append(Paragraph("Algorithm 1: Automated Data Cleaning &amp; Role Auto-Detection", styles["SubHeading"]))
    for step in [
        "1. Validate file extension (.csv, .xls, .xlsx) and enforce maximum size limit (50 MB).",
        "2. Parse raw bytes using Pandas with multi-encoding fallback (UTF-8, UTF-8-SIG, Latin-1) or Excel engine (openpyxl / xlrd).",
        "3. Strip whitespace from column headers, drop completely empty rows, and remove exact duplicate records while counting removed duplicates.",
        "4. Detect currency-formatted strings (e.g., '$1,250.00') via regex and coerce to float64 numerical columns.",
        "5. Classify each column into numerical, datetime, categorical, or text types and assign semantic roles (revenue, profit, date, customer, product, quantity, category, region, order_id) using priority keyword heuristics.",
        "6. Impute missing numerical fields with column median (or 0.0) and categorical fields with 'Unknown'; sort chronologically by detected date column; output cleaned CSV and completeness quality_report JSON.",
    ]:
        story.append(Paragraph(step, styles["Bullet"]))

    story.append(Paragraph("Algorithm 2: Multi-Model Time-Series Sales Forecasting", styles["SubHeading"]))
    for step in [
        "1. Aggregate cleaned dataset into continuous daily revenue totals, reindexing missing calendar days to 0.0.",
        "2. Engineer temporal features: sequential days_since_start, day_of_week, day_of_month, month, and cyclical Fourier terms sin(2*pi*dow/7), cos(2*pi*dow/7).",
        "3. Split historical series (80% train / 20% validation) to evaluate MAE, RMSE, and MAPE residuals.",
        "4. Fit selected model (XGBRegressor, RandomForestRegressor, LinearRegression, or seasonal-drift Moving Average) on full history and forecast horizon_days (7, 30, or 90).",
        "5. Compute horizon-scaled 90% prediction intervals (+/- 1.64 * residual_std * horizon_scale) clamped at non-negative lower bounds.",
    ]:
        story.append(Paragraph(step, styles["Bullet"]))

    story.append(PageBreak())
    story.append(Paragraph("Algorithm 3: RFM Extraction &amp; K-Means Customer Segmentation", styles["SubHeading"]))
    for step in [
        "1. Group transactional rows by Customer ID to compute Recency (days since last order), Frequency (distinct orders), and Monetary value (total revenue).",
        "2. Standardize [Recency, Frequency, Monetary] features using StandardScaler (zero mean, unit variance).",
        "3. Fit K-Means clustering (default k up to 5 clusters, n_init=10) and score clusters via composite weighted RFM health (0.45*Monetary + 0.30*Frequency + 0.25*(1 - Recency)).",
        "4. Assign ranked labels: VIP Customers, Loyal Customers, Potential Customers, At-Risk Customers, and Lost Customers, along with segment revenue shares and average order values.",
    ]:
        story.append(Paragraph(step, styles["Bullet"]))

    story.append(Paragraph("Algorithm 4: Isolation Forest &amp; Statistical Anomaly Detection", styles["SubHeading"]))
    for step in [
        "1. Aggregate daily [revenue, order_count, avg_order_value] metrics.",
        "2. When >= 12 days exist, train Isolation Forest (contamination parameter 0.01–0.25); otherwise apply Z-score (|z| > 2.0) or transaction-level IQR fallback.",
        "3. Compute rolling centered median baseline as expected value and classify severity (High, Medium, Low) based on deviation ratio and standard deviation multiple.",
    ]:
        story.append(Paragraph(step, styles["Bullet"]))

    story.append(Paragraph("Algorithm 5: Grounded Ask InsightAI Safe Query Router", styles["SubHeading"]))
    for step in [
        "1. Pre-compute verified overview, product, regional, customer, forecast, RFM, and anomaly statistics in Python.",
        "2. Match user natural-language question to approved analytical intents (forecast, product_performance, revenue_trend, customer_targeting, regional_breakdown, risk_and_anomalies, general_overview) without executing arbitrary SQL or Python.",
        "3. Optionally refine phrasing through configured LLM provider (OpenAI / Anthropic / Gemini) with strict instruction to preserve verified numbers, or return rule-based response + Recharts chart payload.",
    ]:
        story.append(Paragraph(step, styles["Bullet"]))

    story.append(PageBreak())
    story.append(Paragraph("4.2 Implementation Approach &amp; Technology Justification", styles["SectionHeading"]))
    story.append(Paragraph(
        "Table VII summarizes the core languages, libraries, and cloud platforms chosen across the full stack along with "
        "their engineering justification.",
        styles["Body"],
    ))
    story.append(Paragraph("TABLE VII TECHNOLOGY STACK &amp; JUSTIFICATION", styles["TableLabel"]))
    story.append(make_table(TECH_JUSTIFICATION, [1.55 * inch, 2.05 * inch, 2.9 * inch], styles))

    story.append(PageBreak())
    story.append(Paragraph("4.3 Testing Approaches", styles["SectionHeading"]))
    story.append(Paragraph(
        "Verification combined automated backend unit/integration testing with Pytest, static linting with Ruff, "
        "frontend unit testing with Vitest, TypeScript compilation checks (`tsc`), Vite production bundling, and live "
        "end-to-end browser verification on Vercel and Render.",
        styles["Body"],
    ))
    story.append(Paragraph("TABLE VIII UNIT TEST CASES (UTC-001 – UTC-008)", styles["TableLabel"]))
    story.append(make_table(UNIT_TESTS, [0.7 * inch, 1.1 * inch, 1.55 * inch, 1.4 * inch, 1.15 * inch, 0.6 * inch], styles))
    story.append(Spacer(1, 10))
    story.append(Paragraph("TABLE IX INTEGRATION TEST CASES (ITC-001 – ITC-008)", styles["TableLabel"]))
    story.append(make_table(INTEGRATION_TESTS, [0.7 * inch, 1.1 * inch, 1.65 * inch, 1.35 * inch, 1.1 * inch, 0.6 * inch], styles))

    # ==================== CHAPTER 5 ====================
    story.append(PageBreak())
    story.append(Paragraph("Chapter 5: RESULTS &amp; DISCUSSION", styles["ChapterTitle"]))
    story.append(Paragraph("5.1 User Interface Representation &amp; Working Modules", styles["SectionHeading"]))
    story.append(Paragraph(
        "The realized InsightAI platform integrates nine interactive dashboard modules inside a unified responsive workspace:",
        styles["Body"],
    ))
    for mod in [
        "<b>Executive Dashboard:</b> Displays 6 live KPI cards with period-over-period percentage indicators alongside interactive Revenue/Profit, Sales Volume, Top Products, Category Donut, Regional Bar, and Customer Growth charts.",
        "<b>Data Upload &amp; Schema Mapper:</b> Drag-and-drop ingestion for CSV/XLS/XLSX files, instant data quality report (completeness score, missing values, duplicates removed), cleaned row preview, and manual role override.",
        "<b>Sales Forecasting:</b> Interactive model selector (XGBoost, Random Forest, Linear Regression, Moving Average), 7/30/90-day horizon toggle, validation error KPIs, and prediction interval chart.",
        "<b>Customer Segmentation:</b> Displays 5 K-Means RFM cohorts, percentage distributions, average purchase values, segment revenue bar chart, and Frequency-vs-Monetary scatter plot.",
        "<b>Anomaly Detection:</b> Visualizes observed vs. rolling baseline revenue with highlighted anomaly markers, sensitivity controls, and severity-ranked explanation cards.",
        "<b>Ask InsightAI &amp; Business Insights:</b> Presents executive summaries, categorized insights, prioritized recommendations, and an interactive chat interface with inline chart rendering.",
        "<b>PDF Reports, Dataset History &amp; Profile:</b> One-click executive PDF generation/download, dataset renaming/re-analysis/deletion, and profile management.",
    ]:
        story.append(Paragraph(f"• {mod}", styles["Bullet"]))

    story.append(PageBreak())
    story.append(Paragraph("5.2 Snapshots of Live System &amp; ML Outputs", styles["SectionHeading"]))
    story.append(Paragraph(
        "Figures 8 through 11 capture live screenshots from the deployed Vercel + Render production application, while "
        "Figures 12 and 13 present verified ML model outputs generated on the 1,503-row demo dataset.",
        styles["Body"],
    ))
    story.append(Paragraph("<b>Landing Page &amp; Value Proposition:</b> Figure 8 demonstrates the obsidian-violet marketing interface featuring the headline 'Turn Your Business Data Into Intelligent Decisions', seamlessly blended analytical imagery, floating forecast indicators, and immediate Get Started / Explore Demo calls-to-action.", styles["Body"]))
    add_figure(story, SHOTS / "landing-hero.jpg", "Fig. 8. UI Snapshot: InsightAI Landing Page Hero", styles)
    story.append(Paragraph("<b>Executive Analytics Dashboard:</b> Figure 9 showcases real-time KPI cards ($2.35M total revenue, 6,331 units, $1.22M profit, 1,503 orders, $1,562.19 AOV, and 65 customers) with period-over-period indicators and interactive daily/monthly/yearly trend charts.", styles["Body"]))
    add_figure(story, SHOTS / "executive-dashboard.jpg", "Fig. 9. UI Snapshot: Executive Analytics Dashboard ($2.35M Demo Dataset)", styles)
    story.append(PageBreak())
    story.append(Paragraph("<b>RFM Customer Segmentation Module:</b> Figure 10 displays the five K-Means behavioral clusters alongside total segment revenue bars and the Frequency-vs-Monetary scatter distribution.", styles["Body"]))
    add_figure(story, ASSETS / "segmentation-ui.jpg", "Fig. 10. UI Snapshot: RFM Customer Segmentation View", styles)
    story.append(Paragraph("<b>Split-Screen Authentication &amp; Demo Workspace:</b> Figure 11 captures the responsive authentication view offering standard email/password registration and a 1-Click Demo Workspace button for instant testing.", styles["Body"]))
    add_figure(story, ASSETS / "auth-ui.jpg", "Fig. 11. UI Snapshot: Split-Screen Authentication &amp; Demo Workspace", styles)
    story.append(PageBreak())
    story.append(Paragraph("<b>Sales Forecasting Output:</b> Figure 12 plots the last 45 historical days alongside the 30-day XGBoost sales projection and shaded 90% confidence interval.", styles["Body"]))
    add_figure(story, ASSETS / "fig12_forecast_results.png", "Fig. 12. 30-Day XGBoost Sales Forecast with 90% Prediction Interval", styles)
    story.append(Paragraph("<b>Isolation Forest Anomaly Output:</b> Figure 13 highlights observed daily revenue against the rolling median baseline, pinpointing high-severity spikes and unexpected revenue drops.", styles["Body"]))
    add_figure(story, ASSETS / "fig13_anomaly_results.png", "Fig. 13. Isolation Forest Revenue Anomaly Timeline on Demo Dataset", styles)
    story.append(PageBreak())
    story.append(Paragraph("5.2.1 Quantitative RFM Segmentation Breakdown on Demo Dataset", styles["SectionHeading"]))
    story.append(Paragraph("Table X-A summarizes the real K-Means clustering output computed across all 65 customers in the 1,503-row demo dataset.", styles["Body"]))
    story.append(make_table(RFM_DEMO_TABLE, [1.35 * inch, 0.85 * inch, 0.85 * inch, 1.15 * inch, 1.0 * inch, 1.3 * inch], styles))

    story.append(PageBreak())
    story.append(Paragraph("5.3 System Environment &amp; Configuration Structure", styles["SectionHeading"]))
    story.append(Paragraph(
        "Table X documents the environment configuration variables governing database connectivity, JWT signing, Celery "
        "execution mode, S3 object storage, configurable LLM providers, and rate limiting.",
        styles["Body"],
    ))
    story.append(Paragraph("TABLE X ENVIRONMENT &amp; SYSTEM CONFIGURATION VARIABLES", styles["TableLabel"]))
    story.append(make_table(ENV_CONFIG, [1.65 * inch, 2.25 * inch, 2.6 * inch], styles))

    story.append(Paragraph("5.4 Final Findings", styles["SectionHeading"]))
    for finding in [
        "<b>Accurate Real-Time BI Metrics:</b> On the 1,503-row Global Retail &amp; SaaS Demo Dataset (65 customers), InsightAI computed $2.35M revenue, $1.22M profit (52.09% avg margin), 6,331 units sold, and $1,562.19 average order value.",
        "<b>Predictive Forecasting Reliability:</b> All four forecasting models (XGBoost, Random Forest, Linear Regression, Moving Average) generated smooth 7/30/90-day projections with calibrated error metrics and confidence intervals.",
        "<b>Actionable RFM &amp; Anomaly Discovery:</b> K-Means cleanly separated VIP, Loyal, Potential, At-Risk, and Lost customers, while Isolation Forest detected injected revenue spikes and drops with quantitative explanations.",
        "<b>Zero-Hallucination Grounding:</b> Ask InsightAI consistently answered analytical questions using verified Python metrics, functioning reliably even with LLM_PROVIDER=none.",
        "<b>High Quality &amp; Performance:</b> Route-level React code splitting cut the initial Vite JS bundle by ~58% (231 kB → 98.13 kB gzipped), and all 7 backend Pytest tests, 4 frontend Vitest tests, and Ruff lint checks passed.",
    ]:
        story.append(Paragraph(f"• {finding}", styles["Bullet"]))

    # ==================== CHAPTER 6 ====================
    story.append(PageBreak())
    story.append(Paragraph("Chapter 6: CONCLUSION &amp; FUTURE SCOPE", styles["ChapterTitle"]))
    story.append(Paragraph("6.1 Conclusion", styles["SectionHeading"]))
    story.append(Paragraph(
        "The B.Tech project <b>InsightAI – AI-Powered Business Intelligence Platform</b> successfully fulfills all functional, "
        "analytical, machine learning, security, and DevOps objectives. By uniting automated Pandas data cleaning, dynamic "
        "Recharts dashboards, multi-model forecasting, K-Means customer segmentation, Isolation Forest anomaly detection, "
        "grounded natural-language querying, and ReportLab PDF generation within a containerized FastAPI + React architecture, "
        "InsightAI provides an accessible, production-verified BI platform deployed live on Vercel and Render.",
        styles["Body"],
    ))
    story.append(Paragraph("6.2 Future Scope", styles["SectionHeading"]))
    for f in [
        "<b>Live Database &amp; SaaS Connectors:</b> Direct integrations with PostgreSQL, MySQL, BigQuery, Shopify, and Stripe webhooks for continuous real-time syncing.",
        "<b>Collaborative Team Workspaces:</b> Organization-level shared datasets, scheduled dashboard snapshots, and fine-grained RBAC permissions.",
        "<b>Scheduled Alert Digests:</b> Automated weekly email and Slack notifications powered by Celery Beat when anomalies or forecast drops exceed thresholds.",
        "<b>Custom Report Builder:</b> Interactive drag-and-drop PDF section customization and multi-currency conversion support.",
    ]:
        story.append(Paragraph(f"• {f}", styles["Bullet"]))

    # ==================== REFERENCES ====================
    story.append(PageBreak())
    story.append(Paragraph("REFERENCES", styles["ChapterTitle"]))
    refs = [
        "1. Ramírez, S. (2024). FastAPI: High Performance Web Framework for Python. Available: https://fastapi.tiangolo.com/",
        "2. Pedregosa, F., Varoquaux, G., Gramfort, A., et al. (2011). Scikit-learn: Machine Learning in Python. Journal of Machine Learning Research, 12, 2825–2830.",
        "3. Chen, T., &amp; Guestrin, C. (2016). XGBoost: A Scalable Tree Boosting System. Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining, 785–794.",
        "4. Liu, F. T., Ting, K. M., &amp; Zhou, Z.-H. (2008). Isolation Forest. Eighth IEEE International Conference on Data Mining (ICDM), 413–422.",
        "5. McKinney, W. (2010). Data Structures for Statistical Computing in Python. Proceedings of the 9th Python in Science Conference (SciPy), 56–61.",
        "6. MacQueen, J. (1967). Some Methods for Classification and Analysis of Multivariate Observations (K-Means). Berkeley Symposium on Mathematical Statistics and Probability, 281–297.",
        "7. Meta Platforms, Inc. (2024). React: The Library for Web and Native User Interfaces. Available: https://react.dev/",
        "8. Recharts Contributors. (2024). Recharts: A Composable Charting Library Built on React Components. Available: https://recharts.org/",
        "9. Bayer, M. (2024). SQLAlchemy 2.0: The Python SQL Toolkit and Object Relational Mapper. Available: https://www.sqlalchemy.org/",
        "10. ReportLab Inc. (2024). ReportLab PDF Library User Guide. Available: https://www.reportlab.com/",
        "11. Celery Project. (2024). Celery Distributed Task Queue Documentation. Available: https://docs.celeryq.dev/",
        "12. Merkel, D. (2014). Docker: Lightweight Linux Containers for Consistent Development and Deployment. Linux Journal, 2014(239).",
    ]
    for r in refs:
        story.append(Paragraph(r, styles["Body"]))

    # ==================== APPENDICES ====================
    story.append(PageBreak())
    story.append(Paragraph("Appendix A: Project Synopsis", styles["ChapterTitle"]))
    story.append(Paragraph(
        "<b>ACROPOLIS INSTITUTE OF TECHNOLOGY &amp; RESEARCH, INDORE</b><br/>"
        "<b>Department of Information Technology</b><br/>"
        "<b>Synopsis On: InsightAI – AI-Powered Business Intelligence Platform</b>",
        styles["Body"],
    ))
    story.append(Paragraph("1. Overview &amp; Problem Statement", styles["SectionHeading"]))
    story.append(Paragraph(
        "Businesses accumulate valuable sales and customer spreadsheets but lack automated pipelines to clean dirty records, "
        "forecast revenue, segment customers, detect anomalies, and answer analytical questions without risking LLM hallucinations.",
        styles["Body"],
    ))
    story.append(Paragraph("2. Proposed Methodology &amp; Technical Stack", styles["SectionHeading"]))
    story.append(Paragraph(
        "Frontend: React 18, TypeScript, Vite, Tailwind CSS, Recharts, Axios. Backend: FastAPI, PostgreSQL, SQLAlchemy, "
        "Alembic, Pandas, NumPy, Scikit-learn, XGBoost, Celery, Redis, ReportLab. DevOps: Docker, GitHub Actions, Vercel, Render, AWS S3/EC2.",
        styles["Body"],
    ))
    story.append(Paragraph(
        "<b>Project Group:</b> Hiral Shah (0827IT231056) | Arham Mehta (0827IT231031) | Divyanshu Patil (0827IT231044) | Hariom Patidar (0827IT231049)",
        styles["Body"],
    ))

    story.append(PageBreak())
    story.append(Paragraph("Appendix B: Guide Interaction Report (Project Log Book)", styles["ChapterTitle"]))
    story.append(Paragraph("TABLE XI PROJECT LOG BOOK", styles["TableLabel"]))
    story.append(make_table(LOG_BOOK, [0.95 * inch, 1.45 * inch, 2.75 * inch, 1.35 * inch], styles))

    story.append(PageBreak())
    story.append(Paragraph("Appendix C: User Manual &amp; Troubleshooting", styles["ChapterTitle"]))
    story.append(Paragraph(
        "<b>Live Web App (Vercel):</b> https://insight-ai-opal-five.vercel.app<br/>"
        "<b>Live Backend API Docs (Render):</b> https://insightai-backend-xcbq.onrender.com/docs",
        styles["Body"],
    ))
    story.append(Paragraph("TABLE XII USER MANUAL OPERATIONS", styles["TableLabel"]))
    story.append(make_table(USER_MANUAL, [1.3 * inch, 3.0 * inch, 2.2 * inch], styles))
    story.append(Spacer(1, 8))
    story.append(Paragraph("Troubleshooting Notes", styles["SubHeading"]))
    for tip in [
        "• <b>Cold Start Delay on Free Tier:</b> Render free tier sleeps after 15 minutes of inactivity; the first request takes ~20–40 seconds while warming up.",
        "• <b>Column Mapping Override:</b> If a spreadsheet uses uncommon headers, review and override column roles directly on the Upload Data schema table.",
        "• <b>LLM Fallback:</b> When LLM_PROVIDER is set to 'none' or no API key is present, InsightAI uses the deterministic rule-based insights engine automatically.",
    ]:
        story.append(Paragraph(tip, styles["Bullet"]))

    story.append(PageBreak())
    story.append(Paragraph("Appendix D: Git / GitHub Commits &amp; Version History", styles["ChapterTitle"]))
    story.append(Paragraph("<b>Repository:</b> https://github.com/hiral1609/InsightAI", styles["Body"]))
    story.append(Paragraph("TABLE XIII GITHUB COMMIT HISTORY", styles["TableLabel"]))
    story.append(make_table(GIT_HISTORY, [0.85 * inch, 0.95 * inch, 0.95 * inch, 3.75 * inch], styles))
