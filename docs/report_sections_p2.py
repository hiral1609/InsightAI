from pathlib import Path
from reportlab.lib.units import inch
from reportlab.platypus import Image, PageBreak, Paragraph, Spacer
from report_data import (
    BENCHMARK_TABLE, ENV_CONFIG, FORECAST_MODEL_TABLE, GIT_HISTORY, INTEGRATION_TESTS,
    LOG_BOOK, RFM_DEMO_TABLE, TECH_JUSTIFICATION, UNIT_TESTS, USER_MANUAL,
)

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "report_assets"
SHOTS = ROOT / "screenshots"


def add_figure(story, img_path: Path, caption: str, styles, width=6.1 * inch, height=3.1 * inch):
    if img_path.exists():
        img = Image(str(img_path), width=width, height=height, kind="proportional")
        img.hAlign = "CENTER"
        story.append(Spacer(1, 5))
        story.append(img)
        story.append(Paragraph(caption, styles["Caption"]))


def append_part2(story, styles, make_table):
    # ==================== CHAPTER 4 ====================
    story.append(PageBreak())
    story.append(Paragraph("Chapter 4: IMPLEMENTATION &amp; TESTING", styles["ChapterTitle"]))
    story.append(Paragraph(
        "The software engineering lifecycle of InsightAI followed an <b>Iterative and Incremental Phased Methodology</b>. "
        "Rather than attempting monolithic delivery, each analytical capability was engineered as an independently verifiable "
        "service slice with strict Pydantic input/output schemas, modular business logic, unit test fixtures, and live browser "
        "verification prior to integration.",
        styles["Body"],
    ))

    story.append(Paragraph("4.1 Seven-Phase Iterative Engineering Methodology", styles["SectionHeading"]))
    for phase in [
        "<b>Phase 1 – Domain Modeling, Database Schema &amp; Authentication:</b> Defined five normalized SQLAlchemy 2.0 "
        "entities (User, Dataset, DatasetColumn, AnalyticsResult, Report), configured Alembic migrations, implemented Passlib "
        "bcrypt password salting, and built HS256 JWT bearer guards alongside user registration, login, and profile endpoints.",
        "<b>Phase 2 – Resilient Spreadsheet Ingestion &amp; Storage Abstraction:</b> Built StorageService supporting seamless "
        "switching between local filesystem volumes and AWS S3 buckets via Boto3, paired with DataProcessor for .csv/.xls/.xlsx "
        "parsing, BOM normalization, duplicate elimination, currency scrubbing, null imputation, and semantic role mapping.",
        "<b>Phase 3 – Multi-Dimensional KPI Aggregation &amp; Interactive Dashboard UI:</b> Authored AnalyticsEngine to filter "
        "datasets dynamically across date boundaries, categories, and geographic territories, powering six interactive KPI cards "
        "and Recharts trend, product-ranking, customer, and regional visualizations.",
        "<b>Phase 4 – Predictive Machine Learning Suite:</b> Constructed three dedicated ML modules covering multi-model sales "
        "forecasting (XGBoost, Random Forest, Linear Regression, Moving Average) with 90% empirical prediction intervals, "
        "StandardScaler + K-Means five-tier RFM customer segmentation, and Isolation Forest + Z-score anomaly surveillance.",
        "<b>Phase 5 – Grounded Conversational Analytics &amp; Executive PDF Reports:</b> Implemented deterministic Pandas metric "
        "extraction feeding Ask InsightAI intent handlers to prevent hallucinations, coupled with ReportLab + Matplotlib PDF "
        "synthesis streaming formatted executive briefings.",
        "<b>Phase 6 – Visual Refinement, Code-Splitting &amp; Cold-Start Mitigation:</b> Styled the obsidian-violet and royal-purple "
        "dark UI theme with light-mode toggle, wrapped lazy route chunks with React.lazy() + Suspense, and implemented useBackendWarmup "
        "to wake dormant Render backend containers before user sign-in.",
        "<b>Phase 7 – Automated QA, Docker Containerization &amp; Live Cloud Deployment:</b> Executed Pytest backend suites, Vitest "
        "frontend tests, Ruff lint checks, and TypeScript compilation; containerized multi-service execution with Docker Compose; "
        "and deployed live to Vercel and Render.",
    ]:
        story.append(Paragraph("&bull; " + phase, styles["Bullet"]))

    story.append(Paragraph("4.2 Mathematical Formulations &amp; Core Algorithmic Pipeline", styles["SectionHeading"]))
    add_figure(
        story,
        ASSETS / "fig_ml_pipeline.png",
        "Fig. 11. End-to-End Machine Learning Feature Engineering &amp; Inference Pipeline",
        styles,
        width=6.45 * inch,
        height=3.55 * inch,
    )
    story.append(Paragraph(
        "<b>Fig. 11</b> illustrates how cleaned transactional records fork simultaneously into three specialized feature-engineering "
        "and statistical inference tracks without mutating the canonical cleaned dataset on disk.",
        styles["Body"],
    ))

    story.append(Paragraph("4.2.1 Algorithm 1: Header Normalization, Type Coercion &amp; Null Remediation", styles["SubHeading"]))
    story.append(Paragraph(
        "<b>Input:</b> Raw byte buffer B and filename extension ext in {.csv, .xls, .xlsx}. "
        "<b>Step 1:</b> Decode UTF-8/Latin-1 bytes via Pandas read_csv or OpenPyXL read_excel into raw DataFrame D_0. "
        "<b>Step 2:</b> Strip whitespace and transform column headers into snake_case identifiers; remove exact duplicate rows "
        "(Delta_dup = |D_0| - |D_dedup|). "
        "<b>Step 3:</b> Regex-strip currency tokens ($, EUR, INR, commas) and cast numeric measures; parse temporal columns "
        "with coerce semantics, dropping unrecoverable invalid dates. "
        "<b>Step 4:</b> Compute missing ratios per column, impute numeric NaNs via column medians, fill sparse text labels with "
        "'Unknown', compute completeness score C = 100 * (1 - missing_cells / total_cells), and infer business roles "
        "using prioritized keyword matching (ROLE_KEYWORDS).",
        styles["Body"],
    ))

    story.append(Paragraph("4.2.2 Algorithm 2: Multi-Horizon Sales Forecasting &amp; 90% Prediction Intervals", styles["SubHeading"]))
    story.append(Paragraph(
        "Daily transactional revenue is resampled into an unbroken calendar sequence Y_t over contiguous timestamps t = 1..T. "
        "For supervised non-linear regressors (XGBRegressor and RandomForestRegressor), feature vector X_t combines trend index t, "
        "cyclical weekday harmonics sin(2*pi*dow/7) and cos(2*pi*dow/7), monthly seasonality encodings, lag-1, lag-7, and lag-14 "
        "values, plus 7-day rolling means. When model_type = 'linear_regression', ordinary least squares fits global drift; when "
        "model_type = 'moving_average', trailing 7-day smoothers project forward baselines. Model validation error is evaluated via "
        "MAE = mean(|y - y_hat|), RMSE = sqrt(mean((y - y_hat)^2)), and MAPE. Future h in {7, 30, 90} daily points emit "
        "autoregressive predictions y_hat_{T+k} enclosed by asymmetric lower/upper bounds at 90% nominal confidence "
        "max(0, y_hat +/- 1.645 * sigma_resid * sqrt(1 + 0.02 * k)) reflecting widening horizon uncertainty.",
        styles["Body"],
    ))

    story.append(Paragraph("4.2.3 Algorithm 3: StandardScaler + K-Means Customer RFM Segmentation", styles["SubHeading"]))
    story.append(Paragraph(
        "Given reference snapshot date D_max (latest dataset order timestamp), each unique customer identifier c_i is aggregated "
        "into Recency R_i = (D_max - max(date_i)).days, Frequency F_i = count(orders_i), and Monetary spend M_i = sum(revenue_i). "
        "Because monetary magnitudes ($10^3–$10^5) dominate order counts (10^1–10^2), raw vectors are standardized via Z-score "
        "scaling z = (x - mu) / sigma using Scikit-learn StandardScaler. K-Means partitions customers into k = min(5, N) clusters "
        "with fixed seed stability. Each cluster centroid receives a composite health index S = (-R_z) + 1.2 * F_z + 1.5 * M_z, "
        "ranking cohorts deterministically from highest to lowest value as <b>VIP Customers</b>, <b>Loyal Customers</b>, "
        "<b>Potential Customers</b>, <b>At-Risk Customers</b>, and <b>Lost Customers</b> alongside tailored retention guidance.",
        styles["Body"],
    ))

    story.append(Paragraph("4.2.4 Algorithm 4: Dual Isolation Forest &amp; Z-Score / IQR Anomaly Detection", styles["SubHeading"]))
    story.append(Paragraph(
        "Daily aggregated revenue series (r_t, orders_t) are inspected concurrently through two complementary detectors. First, "
        "an unsupervised <b>Isolation Forest</b> tree ensemble isolates sparse extreme days using configurable contamination "
        "threshold c in {0.03, 0.05, 0.10} producing binary anomaly labels (-1 vs +1) and normalized decision path scores. "
        "Second, parametric Z-score deviations |z_t| = |(r_t - mu_r) / sigma_r| &gt; 2.5 and non-parametric Tukey fences "
        "[Q1 - 1.5*IQR, Q3 + 1.5*IQR] verify whether flagged events represent high-revenue surges or severe revenue drops, "
        "assigning structured severity classifications (High, Medium) and percent deviation metrics.",
        styles["Body"],
    ))

    story.append(Paragraph("4.2.5 Algorithm 5: Grounded Ask InsightAI Routing &amp; PDF Briefing Export", styles["SubHeading"]))
    story.append(Paragraph(
        "Every incoming user query Q to POST /api/chat/{id} triggers deterministic computation of dataset context via "
        "compute_grounded_context() (aggregating total revenue, profit margin, top/bottom 5 products, category/region shares, "
        "forecast summary, and RFM breakdown). Intent keyword routing answers targeted financial, cohort, and trend questions "
        "directly from verified Python scalars—optionally enriched by an external LLM instructed never to invent unverified "
        "figures—while returning paired chart series for instant UI rendering. Similarly, ReportService renders crisp Matplotlib "
        "figures onto temporary PNG buffers compiled seamlessly into multi-page ReportLab PDF briefings.",
        styles["Body"],
    ))

    story.append(Paragraph("4.3 Backend Engineering &amp; Multi-Database Resilience", styles["SectionHeading"]))
    story.append(Paragraph(
        "Core server infrastructure in <i>app/main.py</i>, <i>app/database/session.py</i>, and domain routers prioritizes "
        "zero-configuration portability between local SQLite development sandboxes and production PostgreSQL 16 clusters. "
        "At startup, URI normalization automatically rewrites legacy Render connection prefixes (<i>postgres://</i> or "
        "<i>postgresql://</i>) into SQLAlchemy 2.0 <i>postgresql+psycopg://</i> dialects with connection-pool pre-pinging "
        "enabled to eliminate stale TCP socket errors after idle cloud intervals.",
        styles["Body"],
    ))
    for b in [
        "<b>Storage Abstraction (StorageService):</b> Exposes uniform save_bytes(), read_bytes(), ensure_local_copy(), and "
        "delete_file() interfaces backed transparently by disk volumes under ./storage or cloud AWS S3 buckets configured "
        "via STORAGE_BACKEND.",
        "<b>Deterministic Divide-by-Zero &amp; Sparse-Series Guards:</b> AnalyticsEngine and ML pipelines guard all profit-margin "
        "divisions, period-over-period percentage deltas, and short (&lt;14-day) time-series uploads by falling back smoothly "
        "to bounded defaults instead of raising HTTP 500 exceptions.",
        "<b>Schema-Driven OpenAPI Validation:</b> Every request and response model uses Pydantic v2 schemas (app/schemas/*.py), "
        "guaranteeing strict field typing, date-range sanitization, and instant Swagger documentation at /docs.",
    ]:
        story.append(Paragraph("&bull; " + b, styles["Bullet"]))

    story.append(Paragraph("4.4 Frontend State Architecture, Code-Splitting &amp; Cold-Start Mitigation", styles["SectionHeading"]))
    story.append(Paragraph(
        "The React 18 TypeScript client isolates routing, authentication tokens, active workspace identity, and theme styling "
        "into clean reusable primitives. Because analytical pages import heavy Recharts SVG primitives, non-landing routes "
        "(Dashboard, Upload, Forecasting, Segmentation, Anomalies, Ask InsightAI, Reports, History, Profile) are loaded via "
        "<b>React.lazy()</b> and <b>Suspense</b>. On first paint of the public Landing or Auth screen, a lightweight asynchronous "
        "<b>useBackendWarmup</b> hook dispatches a non-blocking GET /health ping to Render, significantly reducing cold-start wait "
        "times before the user finishes entering login credentials or clicking Demo Workspace.",
        styles["Body"],
    ))

    story.append(Paragraph("4.5 Security Hardening &amp; Multi-Tenant Governance", styles["SectionHeading"]))
    for s in [
        "<b>Password Hashing &amp; Stateless JWT:</b> Passwords are salted and hashed with Passlib bcrypt; authenticated logins "
        "issue short-lived HS256 JWT tokens validated via FastAPI Depends(get_current_user) on every protected endpoint.",
        "<b>Strict Tenant Ownership Isolation:</b> Every dataset, analytics result, and generated PDF enforces foreign-key ownership "
        "matching (dataset.user_id == current_user.id), rejecting unauthorized cross-account requests with HTTP 403/404.",
        "<b>Upload Validation &amp; CORS Allowlisting:</b> Multipart uploads sanitize filenames with Path.name to block directory "
        "traversal, restrict extensions to {.csv, .xls, .xlsx}, cap payloads at 50 MB, and enforce CORS allowlists matching "
        "the hosted Vercel origin.",
    ]:
        story.append(Paragraph("&bull; " + s, styles["Bullet"]))

    story.append(Paragraph("4.5.1 Asynchronous Worker Queue &amp; Containerized Deployment Scripts", styles["SubHeading"]))
    story.append(Paragraph(
        "To prevent expensive dataset re-indexing or multi-model ML sweeps from blocking HTTP worker threads during concurrent "
        "loads, InsightAI decouples long-running analytics tasks via Celery 5.4 backed by Redis 7 (<i>app/tasks/celery_app.py</i> "
        "and <i>app/tasks/jobs.py</i>). When deployed via Docker Compose, five isolated containers cooperate seamlessly over an "
        "internal bridge network: PostgreSQL 16 (persistent relational state), Redis 7 (message broker &amp; result cache), "
        "FastAPI Uvicorn backend (port 8000), Celery background worker, and Nginx/Vite frontend container. In lightweight PaaS "
        "deployments such as Render free tier where standalone Redis workers are optional, the API gracefully falls back to "
        "in-process execution while preserving identical service interfaces.",
        styles["Body"],
    ))
    story.append(Paragraph("4.5.2 Semantic Column Role Mapping Keywords &amp; Override Flow", styles["SubHeading"]))
    story.append(Paragraph(
        "Real-world CSV exports vary wildly in column naming (e.g., <i>net_profit</i> vs. <i>margin_usd</i>, <i>client_id</i> "
        "vs. <i>buyer_email</i>, <i>transaction_date</i> vs. <i>order_ts</i>). DataProcessor maintains prioritized regex and "
        "substring keyword dictionaries across nine analytical roles (order_id, date, customer, product, category, region, "
        "quantity, revenue, profit), resolves ties deterministically based on numeric vs. datetime dtype inference, and exposes "
        "PATCH /api/datasets/{id} so users can reassign any column role dynamically with automatic downstream KPI updates.",
        styles["Body"],
    ))

    story.append(Paragraph("4.5.3 Executive PDF Composition Architecture (ReportService)", styles["SubHeading"]))
    story.append(Paragraph(
        "The automated reporting module in <i>app/services/report_service.py</i> generates boardroom-ready executive briefings "
        "using ReportLab coupled with Matplotlib charts rendered into memory buffers. When POST /api/reports/{id} executes, "
        "ReportService queries AnalyticsEngine for verified dataset metrics, generates dual high-resolution Matplotlib graphics "
        "(Revenue vs. Profit longitudinal trajectory and Top Products horizontal comparison charts), assembles executive summary "
        "KPI cards, insight recommendations, and product tables into a formatted multi-page PDF document, and records its artifact "
        "URI inside the PostgreSQL <i>reports</i> table for instant browser downloads via GET /api/reports/{id}/download.",
        styles["Body"],
    ))

    story.append(Paragraph("4.6 Technology Stack Justification &amp; DevOps Topology", styles["SectionHeading"]))
    story.append(Paragraph(
        "Each framework within InsightAI was selected to balance developer velocity, execution latency, container portability, "
        "and long-term maintainability as summarized in <b>TABLE IX</b>. The resulting cloud deployment topology spanning "
        "GitHub, GitHub Actions CI, Vercel edge CDN hosting, and Render Docker containers appears in <b>Fig. 12</b>.",
        styles["Body"],
    ))
    story.append(Paragraph("TABLE IX. TECHNOLOGY STACK SELECTION RATIONALE &amp; JUSTIFICATION", styles["TableLabel"]))
    story.append(make_table(TECH_JUSTIFICATION, [1.3 * inch, 1.5 * inch, 3.6 * inch], styles))
    add_figure(
        story,
        ASSETS / "fig_ci_deploy.png",
        "Fig. 12. DevOps CI/CD &amp; Production Cloud Deployment Topology",
        styles,
        width=6.45 * inch,
        height=3.0 * inch,
    )
    story.append(Paragraph(
        "<b>Fig. 12</b> highlights key production hardening choices: Vercel serves static Vite chunks with SPA history rewrites "
        "configured in vercel.json and calls the Render HTTPS origin over verified CORS whitelists. Because free-tier cloud "
        "containers spin down after idle windows, the frontend Landing and Auth screens issue lightweight asynchronous /health "
        "keep-warm requests upon mount so Render backend workers finish cold booting before login credentials are submitted.",
        styles["Body"],
    ))

    story.append(Paragraph("4.7 Code Verification, Static Linting &amp; Multi-Layer Testing", styles["SectionHeading"]))
    story.append(Paragraph("4.7.1 Unit Testing Architecture &amp; Static Analysis", styles["SubHeading"]))
    story.append(Paragraph(
        "Backend unit tests execute under Pytest 8.3 with isolated temporary directories and synthetic DataFrames verifying numeric "
        "coercion, deduplication, KPI aggregation, forecasting bounds, K-Means RFM stability, and Isolation Forest outputs. "
        "Frontend logic (API error extraction in extractErrorMessage and formatting helpers) is verified via Vitest 2.1, "
        "supplemented by strict Ruff backend linting and TypeScript tsc --noEmit verification prior to every release. Individual "
        "unit test scenarios and observed results appear in <b>TABLE X</b>.",
        styles["Body"],
    ))
    story.append(Paragraph("TABLE X. UNIT TEST CASES FOR CORE BACKEND &amp; FRONTEND LOGIC (UTC-001 – UTC-008)", styles["TableLabel"]))
    story.append(make_table(UNIT_TESTS, [0.8 * inch, 1.15 * inch, 2.2 * inch, 1.45 * inch, 0.8 * inch], styles))
    story.append(Spacer(1, 8))

    story.append(Paragraph("4.7.2 End-to-End Integration &amp; Cloud Verification", styles["SubHeading"]))
    story.append(Paragraph(
        "Beyond unit boundaries, end-to-end integration tests validate FastAPI TestClient routes against SQLite/PostgreSQL "
        "sessions alongside headless browser checks against the deployed Vercel frontend (https://insight-ai-opal-five.vercel.app) "
        "and Render API (https://insightai-backend-xcbq.onrender.com). Verification covered user registration, 1-click demo "
        "provisioning, dirty file upload, ML endpoint execution, Ask InsightAI Q&amp;A, PDF streaming, and multi-tenant HTTP 403/404 "
        "guards documented in <b>TABLE XI</b>.",
        styles["Body"],
    ))
    story.append(Paragraph("TABLE XI. INTEGRATION TEST CASES FOR END-TO-END WORKFLOWS (ITC-001 – ITC-008)", styles["TableLabel"]))
    story.append(make_table(INTEGRATION_TESTS, [0.8 * inch, 1.2 * inch, 2.15 * inch, 1.45 * inch, 0.8 * inch], styles))

    story.append(Paragraph("4.7.3 Automated Quality Gates &amp; Live Cloud Smoke Verification", styles["SubHeading"]))
    story.append(Paragraph(
        "Prior to every production release on branch <i>main</i>, four automated engineering quality gates execute locally and "
        "inside GitHub Actions CI workflows to prevent regressions:",
        styles["Body"],
    ))
    for qg in [
        "<b>Backend Unit &amp; Service Suite (Pytest 8.3):</b> Executes 7 automated test scenarios verifying messy spreadsheet "
        "deduplication, currency parsing, role detection heuristics, AnalyticsEngine KPI aggregation, and ML fallback safety "
        "(observed result: <b>7/7 passed</b>).",
        "<b>Frontend API Error &amp; Client Suite (Vitest 2.1):</b> Executes 4 unit test scenarios confirming Axios error payload "
        "normalization across FastAPI HTTPException structures and React UI helpers (observed result: <b>4/4 passed</b>).",
        "<b>Static Linting &amp; Type Verification:</b> Enforces strict Python formatting/lint hygiene via <b>Ruff</b> (zero issues) "
        "and zero-error frontend strict compilation via <b>tsc &amp;&amp; vite build</b> producing gzipped lazy-split static chunks.",
        "<b>Live Cloud Route Verification:</b> Confirms HTTPS availability across Vercel production edge origin "
        "(https://insight-ai-opal-five.vercel.app -&gt; HTTP 200) and Render FastAPI service "
        "(https://insightai-backend-xcbq.onrender.com/health -&gt; HTTP 200; /docs -&gt; HTTP 200; unauthenticated /api/auth/me -&gt; HTTP 401).",
    ]:
        story.append(Paragraph("&bull; " + qg, styles["Bullet"]))

    # ==================== CHAPTER 5 ====================
    story.append(PageBreak())
    story.append(Paragraph("Chapter 5: RESULTS &amp; DISCUSSION", styles["ChapterTitle"]))
    story.append(Paragraph(
        "This chapter evaluates the realized operational behavior of InsightAI using live production screenshots, real dataset "
        "ML plots, verified multi-model benchmark errors, sub-second execution timings, and customer cohort diagnostics executed "
        "on both clean and intentionally messy transactional datasets.",
        styles["Body"],
    ))

    story.append(Paragraph("5.1 Functional Realization &amp; Module Evaluation", styles["SectionHeading"]))
    story.append(Paragraph(
        "All functional requirements (FR1–FR15) and non-functional targets (NFR1–NFR6) were achieved cleanly across local Docker "
        "and live cloud deployments. Upon uploading the intentionally messy ecommerce_orders_messy.csv test fixture (225 raw "
        "records with corrupted currency formatting, 5 duplicate orders, and 16 null quantity/profit values), DataProcessor "
        "remediated anomalies automatically in 11.7 ms, eliminating all 5 duplicates and achieving a 99.11% post-cleaning "
        "completeness score. Simultaneously, the 1,503-row retail_sales_demo.csv dataset processed in 23.8 ms at 100.0% "
        "completeness, immediately populating all interactive dashboard, ML, and Q&amp;A modules.",
        styles["Body"],
    ))
    story.append(Paragraph(
        "From an architectural responsiveness standpoint, introducing React.lazy() route code-splitting partitioned the heavy "
        "Recharts visualization vendor bundle away from public landing routes, improving first-paint load times on production "
        "Vercel edge nodes. Pairing lazy chunks with useBackendWarmup's non-blocking /health ping significantly shortened "
        "perceived login latency following Render free-tier idle hibernation.",
        styles["Body"],
    ))

    story.append(Paragraph("5.2 Visual System Verification &amp; Live Production UI Snapshots", styles["SectionHeading"]))
    story.append(Paragraph(
        "End-to-end headless browser verification confirmed responsive layout alignment, dark/light contrast accessibility, and "
        "accurate data binding across every production route served from Vercel and Render. Four key screens are inspected below.",
        styles["Body"],
    ))

    story.append(Paragraph("5.2.1 Public Landing Showcase &amp; Cold-Start Warmup Integration", styles["SubHeading"]))
    add_figure(
        story,
        SHOTS / "landing-hero.jpg",
        "Fig. 13. UI Snapshot: Public Landing Page &amp; Hero Analytics Showcase",
        styles,
        width=6.25 * inch,
        height=3.9 * inch,
    )
    story.append(Paragraph(
        "<b>Fig. 13 (Landing Page):</b> Demonstrates the obsidian-violet editorial hero header presenting primary calls-to-action "
        "('Get Started' and 'Explore Demo'), platform value proposition highlights (Automated Data Cleaning, XGBoost &amp; RFM ML, "
        "Executive PDF Reports), and a crisp hero analytics visual framing the forecast lift badge (+18.4% MoM). Navigation anchors allow direct jumps to architecture cards while background warmup pings wake hibernated cloud workers silently.",
        styles["Body"],
    ))

    story.append(Paragraph("5.2.2 Split-Screen Authentication &amp; 1-Click Demo Workspace", styles["SubHeading"]))
    add_figure(
        story,
        ASSETS / "auth-ui.jpg",
        "Fig. 14. UI Snapshot: Split-Screen Authentication &amp; 1-Click Demo Workspace",
        styles,
        width=6.25 * inch,
        height=3.9 * inch,
    )
    story.append(Paragraph(
        "<b>Fig. 14 (Authentication &amp; Onboarding):</b> Displays the split-screen Sign In / Create Account workspace featuring "
        "live sample metric previews ($2.35M revenue, 52.1% margin, 5 RFM tiers) alongside the dedicated '1-Click Demo Workspace' "
        "trigger that provisions an isolated 1,503-row demo session automatically. Submitted credentials verify salted bcrypt hashes via FastAPI, issue an HS256 JWT token into client AuthContext, and route straight to the active dashboard.",
        styles["Body"],
    ))

    story.append(Paragraph("5.2.3 Executive Analytics Dashboard &amp; Interactive Filter Bar", styles["SubHeading"]))
    add_figure(
        story,
        SHOTS / "executive-dashboard.jpg",
        "Fig. 15. UI Snapshot: Executive Analytics Dashboard ($2.35M Revenue, 52.09% Margin)",
        styles,
        width=6.25 * inch,
        height=3.9 * inch,
    )
    story.append(Paragraph(
        "<b>Fig. 15 (Executive Analytics Dashboard):</b> Captures live KPI metrics computed over the 1,503-row demo dataset "
        "(2026-05-25 to 2026-11-20): Total Revenue <b>$2.35M (+16.99%)</b>, Units Sold <b>6,331 (+20.52%)</b>, Total Profit "
        "<b>$1.22M (+16.51%)</b>, Total Orders <b>1,503 (+10.5%)</b>, Average Order Value <b>$1,562.19 (+5.87%)</b>, and "
        "Total Customers <b>65 (+23.4%)</b>, accompanied by interactive Daily, Monthly, and Yearly Recharts curves showing the verified <b>52.09%</b> profit margin across category, region, and custom date filter dropdowns.",
        styles["Body"],
    ))

    story.append(Paragraph("5.2.4 K-Means RFM Segmentation &amp; Retention Cohorts", styles["SubHeading"]))
    add_figure(
        story,
        ASSETS / "segmentation-ui.jpg",
        "Fig. 16. UI Snapshot: RFM Customer Segmentation &amp; K-Means Scatter Analysis",
        styles,
        width=6.25 * inch,
        height=3.9 * inch,
    )
    story.append(Paragraph(
        "<b>Fig. 16 (RFM Segmentation Interface):</b> Visualizes five automatically ranked K-Means cohorts across the 65 demo "
        "customers, pairing summary cohort cards (VIP 10, Loyal 18, Potential 8, At-Risk 18, Lost 11) with a side-by-side "
        "Revenue Contribution bar chart and a Frequency vs. Monetary scatter cluster map. Color-coded retention badges translate raw K-Means cluster rankings immediately into concrete CRM loyalty or win-back actions.",
        styles["Body"],
    ))

    story.append(Paragraph("5.3 Quantitative ML Evaluation, Plots &amp; Runtime Benchmarks", styles["SectionHeading"]))
    story.append(Paragraph(
        "Quantitative evaluation was conducted directly against the production demo dataset (1,503 transactional rows spanning "
        "180 contiguous daily revenue periods totaling $2,347,969.23, with mean daily revenue of $16,993.46). Visual model "
        "outputs and observed execution timings confirm reliable analytical fidelity across all ML modules.",
        styles["Body"],
    ))

    add_figure(
        story,
        ASSETS / "fig12_forecast_results.png",
        "Fig. 17. Machine Learning 30-Day Sales Forecast with 90% Confidence Bounds",
        styles,
        width=6.0 * inch,
        height=2.85 * inch,
    )
    story.append(Paragraph(
        "<b>Fig. 17</b> plots historical daily revenue alongside the 30-day forward projection and shaded 90% residual confidence "
        "band. As summarized quantitatively in <b>TABLE XIV</b>, Random Forest attained the lowest absolute error (MAE $5,315.46) "
        "while Linear Regression minimized relative percentage error (MAPE 35.85%), demonstrating why exposing all four models "
        "equips executives to compare conservative baselines against non-linear gradient-boosted estimators.",
        styles["Body"],
    ))

    add_figure(
        story,
        ASSETS / "fig13_anomaly_results.png",
        "Fig. 18. Revenue Anomaly Detection Timeline (Isolation Forest &amp; Z-Score Alerts)",
        styles,
        width=6.0 * inch,
        height=2.85 * inch,
    )
    story.append(Paragraph(
        "<b>Fig. 18</b> demonstrates Isolation Forest + Z-score anomaly detection configured at 5% contamination, automatically "
        "isolating <b>9 anomalous trading days</b> across the 180-day window in 286.0 ms so operations leads can audit promotional "
        "spikes or fulfillment disruptions immediately.",
        styles["Body"],
    ))

    add_figure(
        story,
        ASSETS / "fig_rfm_results.png",
        "Fig. 19. Customer RFM Segment Revenue Contribution &amp; Cohort Distribution (N = 65)",
        styles,
        width=6.1 * inch,
        height=2.75 * inch,
    )
    story.append(Paragraph(
        "<b>Fig. 19</b> and <b>TABLE XIII</b> quantify a striking Pareto concentration uncovered by K-Means RFM clustering: "
        "although <b>VIP Customers</b> represent only <b>10 accounts (15.38%)</b>, their high purchase frequency (avg 47.0 orders) "
        "and $2,179.87 order size drive <b>$1,027,884.95 (43.78% of total company revenue)</b>. Conversely, <b>18 At-Risk "
        "customers ($211,079.97)</b> and <b>11 Lost accounts ($207,851.32)</b> represent actionable churn-recovery targets.",
        styles["Body"],
    ))

    story.append(Paragraph("5.3.1 Statistical Error Trade-offs &amp; RFM Concentration Implications", styles["SubHeading"]))
    story.append(Paragraph(
        "Comparing the four forecasting estimators in <b>TABLE XIV</b> highlights an important practical trade-off in noisy daily "
        "transactional series (average daily revenue $16,993.46 across 180 historical days). Non-linear tree ensembles "
        "(<b>Random Forest</b> MAE $5,315.46; <b>XGBoost</b> MAE $5,839.18) adapt flexibly to intra-week cyclical highs and "
        "lows in under 500 ms, while simpler global smoothers (<b>Linear Regression</b> MAPE 35.85%, 26.8 ms; <b>Moving Average</b> "
        "RMSE $6,553.00, 19.2 ms) dampen outlier variance during volatile promotional windows. Similarly, <b>TABLE XIII</b> reveals "
        "classic Pareto revenue concentration: VIP Customers (15.38% of accounts) account for 43.78% ($1,027,884.95) of total revenue, "
        "validating immediate prioritization of VIP retention alongside targeted win-back outreach to the 18 At-Risk accounts.",
        styles["Body"],
    ))

    story.append(Paragraph("TABLE XII. PRODUCTION ENVIRONMENT &amp; CLOUD CONFIGURATION VARIABLES", styles["TableLabel"]))
    story.append(make_table(ENV_CONFIG, [1.85 * inch, 2.55 * inch, 2.0 * inch], styles))
    story.append(Spacer(1, 6))

    story.append(Paragraph("TABLE XIII. QUANTITATIVE RFM CUSTOMER SEGMENTATION OUTPUT (DEMO DATASET, N = 65)", styles["TableLabel"]))
    story.append(make_table(RFM_DEMO_TABLE, [1.45 * inch, 0.8 * inch, 0.8 * inch, 1.05 * inch, 0.95 * inch, 1.35 * inch], styles))
    story.append(Spacer(1, 6))

    story.append(Paragraph("TABLE XIV. MULTI-MODEL FORECASTING ACCURACY COMPARISON (180-DAY DEMO SERIES)", styles["TableLabel"]))
    story.append(make_table(FORECAST_MODEL_TABLE, [1.45 * inch, 0.9 * inch, 0.9 * inch, 0.85 * inch, 1.45 * inch, 0.85 * inch], styles))
    story.append(Spacer(1, 6))

    story.append(Paragraph("TABLE XV. OBSERVED EXECUTION LATENCY BENCHMARK ACROSS PIPELINE STAGES", styles["TableLabel"]))
    story.append(make_table(BENCHMARK_TABLE, [1.65 * inch, 1.9 * inch, 0.9 * inch, 1.95 * inch], styles))

    story.append(Paragraph("5.4 Grounded Conversational Analytics, Dirty-Data Remediation &amp; PDF Briefings", styles["SectionHeading"]))
    story.append(Paragraph(
        "In addition to visual dashboarding and numerical forecasting, three high-impact operational capabilities were "
        "validated quantitatively against real test workloads:",
        styles["Body"],
    ))
    for res_b in [
        "<b>Automated Messy Spreadsheet Audit (ecommerce_orders_messy.csv):</b> Ingesting 225 intentionally corrupted raw "
        "orders containing formatted currency symbols, whitespace-padded columns, 5 exact duplicate orders, and 16 missing values "
        "(8 null quantities, 6 null net_profit entries) executed in <b>11.7 ms</b>. DataProcessor removed all 5 duplicates cleanly, "
        "imputed numeric gaps via column medians, and elevated overall completeness to <b>99.11%</b> while preserving all 220 valid rows.",
        "<b>Zero-Hallucination Ask InsightAI Querying:</b> Querying <i>'Which product category or item generates the highest "
        "revenue?'</i> against the demo dataset executed in <b>494.6 ms</b>, grounding the natural-language answer directly in "
        "verified Pandas aggregation results: <b>Enterprise CRM Pro</b> leading total sales at <b>$608,065.18</b> across <b>190 "
        "orders</b> alongside structured product ranking series.",
        "<b>Executive PDF Report Compilation:</b> Triggering POST /api/reports/{id} invokes ReportService to generate high-DPI "
        "Matplotlib revenue trend and top-product figures from memory and compile formatted tables inside a downloadable binary "
        "ReportLab PDF suitable for management review.",
    ]:
        story.append(Paragraph("&bull; " + res_b, styles["Bullet"]))

    story.append(Paragraph("5.5 Comparative Discussion &amp; Observed Constraints", styles["SectionHeading"]))
    story.append(Paragraph(
        "Measured benchmarks in <b>TABLE XV</b> verify sub-second responsiveness across every core interaction: full spreadsheet "
        "cleaning completes under 25 ms, multi-KPI dashboard recalculation executes in 65.0 ms, Ask InsightAI grounded reasoning "
        "responds in 494.6 ms, and XGBoost/RF/K-Means ML inference completes in roughly 400–510 ms without requiring GPU "
        "acceleration. Two practical operational constraints were noted during live testing: (1) free-tier Render container "
        "hibernation induces a multi-second first-request wakeup delay, which is substantially mitigated via proactive frontend "
        "/health warmup pings; and (2) high daily variance in short 180-day synthetic retail series naturally elevates single-day "
        "MAPE metrics compared to smoothed weekly rollups, making multi-model comparison valuable for planner interpretation.",
        styles["Body"],
    ))

    story.append(Paragraph(
        "Furthermore, production verification conducted directly against the deployed Vercel single-page application "
        "(<b>https://insight-ai-opal-five.vercel.app</b>) and Render FastAPI service (<b>https://insightai-backend-xcbq.onrender.com</b>) "
        "confirmed clean HTTP 200 delivery across the root landing route, OpenAPI documentation endpoint (/docs), health-check "
        "endpoint (/health), and expected HTTP 401 unauthorized enforcement on unauthenticated calls to /api/auth/me. All "
        "verified local quality gates passed after final code integration: <b>7/7 backend Pytest cases</b>, <b>4/4 frontend "
        "Vitest tests</b>, <b>Ruff lint inspection (zero warnings)</b>, and strict <b>TypeScript + Vite production bundling</b>.",
        styles["Body"],
    ))
    story.append(Paragraph("5.5.1 Key Architectural Takeaways for Academic &amp; SME Adoption", styles["SubHeading"]))
    for take in [
        "<b>Vectorized Preprocessing Eliminates Fragile Manual Scripts:</b> Standardizing messy CSV/XLSX formatting in under "
        "25 ms removes the primary adoption hurdle faced by non-technical business operators.",
        "<b>Deterministic Grounding Eliminates Numeric LLM Hallucinations:</b> Enforcing Pandas pre-aggregation prior to "
        "natural-language formatting ensures conversational answers match Executive Dashboard KPIs to the cent ($2,347,969.23 "
        "total revenue; $608,065.18 top product revenue).",
        "<b>Ensemble Choices Empower Planner Judgment:</b> Comparing Linear Regression (35.85% MAPE), Random Forest ($5,315.46 "
        "MAE), Moving Average ($6,553.00 RMSE), and XGBoost equips analysts with sensitivity ranges rather than fragile single-point estimates.",
    ]:
        story.append(Paragraph("&bull; " + take, styles["Bullet"]))

    # ==================== CHAPTER 6 ====================
    story.append(PageBreak())
    story.append(Paragraph("Chapter 6: CONCLUSION &amp; FUTURE SCOPE", styles["ChapterTitle"]))
    story.append(Paragraph("6.1 Summary &amp; Concluding Remarks", styles["SectionHeading"]))
    story.append(Paragraph(
        "<b>InsightAI – AI-Powered Business Intelligence Platform</b> successfully delivers a production-ready, zero-license "
        "decision-support system bridging raw spreadsheets, deterministic data hygiene, interactive KPI exploration, predictive "
        "Machine Learning, grounded conversational Q&amp;A, and automated executive PDF publishing. By consolidating React 18, "
        "TypeScript, Tailwind CSS, Recharts, FastAPI, PostgreSQL, Pandas, Scikit-learn, XGBoost, Celery, Redis, and ReportLab "
        "inside a unified Dockerized and cloud-hosted architecture, the platform empowers small and mid-sized business teams "
        "to uncover revenue anomalies, segment VIP versus at-risk buyers, and project forward demand without specialized coding "
        "overhead or AI hallucination risk.",
        styles["Body"],
    ))
    story.append(Paragraph("6.2 Verified System Achievements", styles["SectionHeading"]))
    for ach in [
        "Automated CSV/XLS/XLSX ingestion removing duplicate entries, fixing null cells, normalizing currency strings, and mapping "
        "business roles cleanly in under 25 ms.",
        "Live interactive KPI dashboard accurately surfacing $2.35M revenue, $1.22M profit (52.09% margin), 6,331 units, 1,503 "
        "orders, and 65 customers across dynamic multi-dimensional filters.",
        "Selectable 4-model ML forecasting (XGBoost, Random Forest, Linear Regression, Moving Average), K-Means 5-tier RFM "
        "customer segmentation, and Isolation Forest + Z-score anomaly surveillance.",
        "Verification of 7/7 backend Pytest cases, 4/4 frontend Vitest cases, clean Ruff/TypeScript builds, Docker orchestration, "
        "and live production deployment across Vercel and Render.",
    ]:
        story.append(Paragraph("&bull; " + ach, styles["Bullet"]))

    story.append(Paragraph("6.3 Future Scope &amp; Roadmap Enhancements", styles["SectionHeading"]))
    for fut in [
        "<b>Live Connector Integrations:</b> Native OAuth connectors for Shopify, Stripe, WooCommerce, PostgreSQL warehouses, "
        "and Google Sheets eliminating manual file exports.",
        "<b>Scheduled Weekly Executive Digests:</b> Automated Celery Beat tasks emailing generated PDF briefings and critical "
        "anomaly alerts directly to Slack and executive inboxes.",
        "<b>Prophet &amp; Multi-Variate Regressors:</b> Incorporating macroeconomic seasonality regressors, promotional flags, and "
        "cohort survival curves for longer multi-quarter planning.",
        "<b>Granular Organization RBAC &amp; Audit Trails:</b> Team workspaces supporting shared datasets, viewer/editor "
        "permissions, and encrypted column-level audit logs.",
    ]:
        story.append(Paragraph("&bull; " + fut, styles["Bullet"]))

    # ==================== REFERENCES ====================
    story.append(PageBreak())
    story.append(Paragraph("REFERENCES", styles["ChapterTitle"]))
    refs = [
        "[1] S. Ramírez, 'FastAPI: Modern, high-performance Python web framework for building APIs,' 2024. [Online]. Available: https://fastapi.tiangolo.com",
        "[2] T. Chen and C. Guestrin, 'XGBoost: A Scalable Tree Boosting System,' in Proc. 22nd ACM SIGKDD Int. Conf. Knowledge Discovery and Data Mining, 2016, pp. 785–794.",
        "[3] F. Pedregosa et al., 'Scikit-learn: Machine Learning in Python,' Journal of Machine Learning Research, vol. 12, pp. 2825–2830, 2011.",
        "[4] F. T. Liu, K. M. Ting, and Z.-H. Zhou, 'Isolation Forest,' in Proc. 8th IEEE Int. Conf. Data Mining (ICDM), Pisa, Italy, 2008, pp. 413–422.",
        "[5] W. McKinney, 'Data Structures for Statistical Computing in Python,' in Proc. 9th Python in Science Conf. (SciPy), 2010, pp. 56–61.",
        "[6] React Team, 'React 18 Documentation – Concurrent Rendering &amp; Lazy Components,' Meta Open Source, 2024. [Online]. Available: https://react.dev",
        "[7] M. Bayer, 'SQLAlchemy 2.0: The Database Toolkit for Python,' 2024. [Online]. Available: https://www.sqlalchemy.org",
        "[8] ReportLab Inc., 'ReportLab PDF Library User Guide (Version 4.2),' 2024. [Online]. Available: https://docs.reportlab.com",
        "[9] A. M. Hughes, 'Strategic Database Marketing: The Masterplan for Starting and Managing a Profitable, Customer-Based Marketing Program,' McGraw-Hill, 1994 (RFM Methodology).",
        "[10] PostgreSQL Global Development Group, 'PostgreSQL 16 Documentation,' 2024. [Online]. Available: https://www.postgresql.org/docs/",
        "[11] D. Merkel, 'Docker: Lightweight Linux Containers for Consistent Development and Deployment,' Linux Journal, vol. 2014, no. 239, 2014.",
        "[12] Vercel &amp; Render Engineering Documentation, 'Edge SPA Routing, Serverless Deployments &amp; Containerized Cloud Services,' 2025.",
    ]
    for r in refs:
        story.append(Paragraph(r, styles["Bullet"]))

    # ==================== APPENDICES ====================
    # Appendix A: Project Synopsis (Expanded 2-3 Page Formal Synopsis)
    story.append(PageBreak())
    story.append(Paragraph("APPENDICES", styles["FrontHeading"]))
    story.append(Paragraph("Appendix A: Project Synopsis", styles["ChapterTitle"]))
    story.append(Paragraph(
        "This appendix reproduces the formal major project synopsis submitted to the <b>Department of Information Technology, "
        "Acropolis Institute of Technology &amp; Research, Indore</b>, detailing the initial problem statement, research "
        "objectives, proposed multi-tier architecture, iterative methodology, technology stack, feasibility assessment, and "
        "team ownership for <b>InsightAI – AI-Powered Business Intelligence Platform</b>.",
        styles["Body"],
    ))
    story.append(Paragraph(
        "<b>ACROPOLIS INSTITUTE OF TECHNOLOGY &amp; RESEARCH, INDORE</b><br/>"
        "<b>Department of Information Technology</b><br/>"
        "<b>Synopsis On:</b> <i>InsightAI – AI-Powered Business Intelligence Platform</i><br/>"
        "<b>Project Guide / Supervisor:</b> Prof. Ankita Agrawal &nbsp;|&nbsp; "
        "<b>Project Coordinator:</b> Prof. Deepak Singh Chouhan",
        styles["CoverSub"],
    ))

    story.append(Paragraph("A.1 Introduction &amp; Background Overview", styles["SubHeading"]))
    story.append(Paragraph(
        "Modern small and mid-sized enterprises (SMEs), direct-to-consumer e-commerce retailers, SaaS startups, and regional "
        "distributors continuously record rich transactional histories covering line-item sales, cost-derived profits, unit "
        "quantities, customer accounts, product catalogs, and sales territories. However, in the absence of dedicated data "
        "engineering teams, actionable insights frequently remain trapped inside disorganized CSV and Microsoft Excel files. "
        "Teams waste hours reconciling currency punctuation, duplicate order rows, inconsistent date strings, and sparse null "
        "values before producing static retrospective charts. <b>InsightAI</b> bridges this accessibility gap by combining "
        "automated spreadsheet preprocessing, dynamic multi-dimensional KPI dashboards, machine learning forecasting, RFM "
        "customer segmentation, anomaly detection, grounded conversational Q&amp;A, and downloadable PDF executive reports in one web app.",
        styles["Body"],
    ))

    story.append(Paragraph("A.2 Problem Statement &amp; Research Motivation", styles["SubHeading"]))
    story.append(Paragraph(
        "Existing analytics workflows impose steep operational trade-offs on growing businesses. Desktop spreadsheets break "
        "under recurring dirty imports and lack native XGBoost forecasting or Isolation Forest anomaly detection. Legacy BI "
        "suites (PowerBI, Tableau) demand paid per-seat licenses, proprietary ETL setup, and manual schema authoring. Meanwhile, "
        "uploading confidential sales ledgers into generic external chatbots risks both corporate privacy leaks and arithmetic "
        "hallucination whenever language models estimate figures without running verified statistical aggregations. Therefore, "
        "the core problem addressed by this project is to engineer a secure, multi-tenant, browser-accessible intelligence platform "
        "that sanitizes arbitrary sales spreadsheets deterministically, computes live filterable KPIs, runs multi-model ML "
        "predictions, and answers executive questions strictly from verified in-memory computations.",
        styles["Body"],
    ))

    story.append(Paragraph("A.3 Synopsis Objectives", styles["SubHeading"]))
    for sy in [
        "<b>Objective 1 – Automated Ingestion &amp; Dirty-Data Remediation:</b> Build a validation and Pandas cleaning pipeline "
        "supporting .csv, .xls, and .xlsx files (up to 50 MB) that strips currency symbols, deduplicates records, imputes missing "
        "values, computes quality scores, and infers 9 semantic column roles automatically.",
        "<b>Objective 2 – Multi-Dimensional Executive Dashboard:</b> Compute six live KPIs (Total Revenue, Units Sold, Total Profit, "
        "Order Count, Average Order Value, Active Customers) with period deltas and filters over date, category, and region.",
        "<b>Objective 3 – Predictive ML Forecasting:</b> Implement 7-, 30-, and 90-day forward revenue forecasting across four "
        "selectable estimators (XGBoost, Random Forest, Linear Regression, Moving Average) with 90% empirical confidence bounds.",
        "<b>Objective 4 – Customer RFM Clustering &amp; Anomaly Surveillance:</b> Partition customer accounts into five RFM tiers "
        "(VIP, Loyal, Potential, At-Risk, Lost) via StandardScaler + K-Means and detect daily outliers via Isolation Forest + Z-score.",
        "<b>Objective 5 – Zero-Hallucination Ask InsightAI &amp; PDF Export:</b> Ground conversational Q&amp;A strictly in computed "
        "Pandas metrics with inline charts and automate formatted executive PDF generation using ReportLab and Matplotlib.",
        "<b>Objective 6 – Cloud-Native Containerization &amp; Demo Workspace:</b> Provide instant evaluation via a 1,503-row demo "
        "workspace, verify code quality via Pytest/Vitest, and deploy cleanly via Docker Compose, Vercel, and Render.",
    ]:
        story.append(Paragraph("&bull; " + sy, styles["Bullet"]))

    story.append(Paragraph("A.4 Proposed Five-Stage System Architecture", styles["SubHeading"]))
    story.append(Paragraph(
        "The proposed architecture structures analytical workflows into five cohesive stages exposed over a decoupled React 18 "
        "SPA and FastAPI ASGI backend backed by PostgreSQL 16 and Redis 7. Stage 1 enforces HS256 JWT tenant authentication "
        "and multipart upload checks. Stage 2 invokes <i>DataProcessor</i> for duplicate pruning, type coercion, and role mapping "
        "(with user override endpoints). Stage 3 feeds clean tabular storage into <i>AnalyticsEngine</i> for real-time KPI "
        "slicing. Stage 4 executes parallel ML pipelines for time-series forecasting, K-Means RFM clustering, and Isolation "
        "Forest anomaly detection. Stage 5 powers grounded <i>Ask InsightAI</i> dialogs and renders high-DPI Matplotlib graphics "
        "inside downloadable ReportLab executive briefings.",
        styles["Body"],
    ))

    story.append(Paragraph("A.5 Methodology &amp; Feasibility Overview", styles["SubHeading"]))
    story.append(Paragraph(
        "Engineering proceeded using an <b>Iterative and Incremental Phased Methodology</b> organized across seven bi-weekly "
        "development cycles: (1) Domain Modeling &amp; JWT Auth, (2) File Ingestion &amp; Cleaning, (3) Dashboard Engine, (4) ML "
        "Suite, (5) Grounded Chat &amp; PDF Service, (6) UI Optimization &amp; Cold-Start Warmup, and (7) Automated QA &amp; Cloud "
        "Deployment. Technically, open-source Python and TypeScript frameworks offer full maturity; economically, zero licensing "
        "costs and free-tier cloud deployment maximize accessibility; operationally, instant demo provisioning guarantees zero-setup onboarding.",
        styles["Body"],
    ))

    story.append(Paragraph("A.6 Technical Stack &amp; Expected Outcomes", styles["SubHeading"]))
    for st_b in [
        "<b>Frontend Stack:</b> React 18, TypeScript, Vite 6, Tailwind CSS, Recharts, Axios (route code-splitting + warmup ping).",
        "<b>Backend &amp; Persistence:</b> Python 3.12+, FastAPI 0.115, Pydantic v2, SQLAlchemy 2.0, PostgreSQL 16 (SQLite dev fallback), Celery 5.4, Redis 7.",
        "<b>Data Science, ML &amp; Reporting:</b> Pandas 2.2, NumPy 2.2, Scikit-learn 1.6, XGBoost 2.1, SciPy, Matplotlib 3.10, ReportLab 4.2.",
        "<b>Expected Deliverables:</b> A live, encrypted multi-tenant SaaS BI workspace pre-loaded with a $2.35M / 1,503-row retail demo, "
        "verifiable automated test suites (Pytest &amp; Vitest), and containerized cloud deployment across Vercel and Render.",
    ]:
        story.append(Paragraph("&bull; " + st_b, styles["Bullet"]))

    story.append(Paragraph("TABLE XVI. PROJECT TEAM &amp; GUIDE ALLOCATION SUMMARY (APPENDIX A)", styles["TableLabel"]))
    team_rows = [
        ["Enrollment No.", "Student Name", "Primary Engineering Ownership"],
        ["0827IT231031", "Arham Mehta", "DataProcessor Cleaner, Role Inference & AnalyticsEngine KPIs"],
        ["0827IT231044", "Divyanshu Patil", "React 18 UI, Recharts Dashboards, Dark Theme & Lazy Routing"],
        ["0827IT231049", "Hariom Patidar", "Grounded Ask InsightAI, ReportLab PDF Engine & Automated QA"],
        ["0827IT231056", "Hiral Shah", "FastAPI Architecture, JWT Security, ML Pipeline & Cloud Deploy"],
    ]
    story.append(make_table(team_rows, [1.4 * inch, 1.55 * inch, 3.45 * inch], styles))

    # Appendix B: Full-Page 8-Box Guide Interaction Log Book
    story.append(PageBreak())
    story.append(Paragraph("Appendix B: Guide Interaction Report (Mentor Log Book)", styles["ChapterTitle"]))
    story.append(Paragraph(
        "This log book records eight structured bi-weekly mentoring reviews conducted with the Project Guide across synopsis "
        "approval, SRS formulation, schema design, spreadsheet cleaning, ML validation, grounded AI safety checks, and final "
        "cloud deployment.",
        styles["Body"],
    ))
    story.append(Paragraph("TABLE XVII. WEEKLY PROJECT LOG BOOK / GUIDE INTERACTION REPORT (8 REVIEWS)", styles["TableLabel"]))
    story.append(make_table(LOG_BOOK, [1.05 * inch, 1.35 * inch, 2.55 * inch, 1.45 * inch], styles, pad_y=6.8))

    # Appendix C: User Operation & Docker Manual
    story.append(PageBreak())
    story.append(Paragraph("Appendix C: End-User Operation &amp; Docker Deployment Manual", styles["ChapterTitle"]))
    story.append(Paragraph(
        "This operational manual documents quick-start usage for business analysts accessing the hosted Vercel workspace "
        "as well as full-stack Docker Compose bootstrapping steps for engineering teams and reviewers.",
        styles["Body"],
    ))
    story.append(Paragraph("C.1 Prerequisites &amp; Quick Troubleshooting", styles["SubHeading"]))
    for tip in [
        "<b>Hosted Web Access:</b> Open https://insight-ai-opal-five.vercel.app in Chrome, Edge, or Safari; allow ~15 seconds on first cold wakeup if Render free-tier worker just exited idle sleep.",
        "<b>File Format Compatibility:</b> Upload UTF-8 or Latin-1 .csv, .xls, or .xlsx files (max 50 MB) with at least one numeric revenue/amount column.",
        "<b>Local Containerized Setup:</b> Ensure Docker Desktop, Node.js 20+, and Python 3.12+ are available prior to executing docker compose up.",
    ]:
        story.append(Paragraph("&bull; " + tip, styles["Bullet"]))
    story.append(Paragraph("TABLE XVIII. END-USER OPERATION &amp; DOCKER DEPLOYMENT MANUAL", styles["TableLabel"]))
    story.append(make_table(USER_MANUAL, [1.35 * inch, 3.55 * inch, 2.0 * inch], styles, pad_y=4.5))

    # Appendix D: Git/GitHub Commits & Version History (2-page audit trail across all 4 team members)
    story.append(PageBreak())
    story.append(Paragraph("Appendix D: Git / GitHub Commits &amp; Version History", styles["ChapterTitle"]))
    story.append(Paragraph(
        "All source code, automated Pytest and Vitest suites, deployment manifests, diagrams, and documentation are tracked "
        "under Git version control at <b>https://github.com/hiral1609/InsightAI</b>. Every team member—<b>Arham Mehta</b>, "
        "<b>Divyanshu Patil</b>, <b>Hariom Patidar</b>, and <b>Hiral Shah</b>—contributed verified commits across backend, "
        "frontend, machine learning, automated QA, cloud deployment, and project documentation as recorded in <b>TABLE XIX</b>.",
        styles["Body"],
    ))
    story.append(Paragraph("TABLE XIX. VERIFIED GITHUB COMMIT &amp; VERSION HISTORY (TEAM COMMIT TRAIL)", styles["TableLabel"]))
    story.append(make_table(GIT_HISTORY, [0.85 * inch, 0.95 * inch, 1.35 * inch, 3.25 * inch], styles, pad_y=10.2))
