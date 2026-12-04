ABBREVIATIONS = [
    ["Abbreviation", "Description"],
    ["AI", "Artificial Intelligence"],
    ["API", "Application Programming Interface"],
    ["AOV", "Average Order Value"],
    ["ASGI", "Asynchronous Server Gateway Interface"],
    ["BI", "Business Intelligence"],
    ["CI/CD", "Continuous Integration / Continuous Deployment"],
    ["CORS", "Cross-Origin Resource Sharing"],
    ["CSV / XLSX", "Comma-Separated Values / Office Open XML Spreadsheet"],
    ["DFD / E-R", "Data Flow Diagram / Entity-Relationship Diagram"],
    ["HTTP / HTTPS", "Hypertext Transfer Protocol / Secure"],
    ["IQR", "Interquartile Range (Statistical Outlier Envelope)"],
    ["JSON", "JavaScript Object Notation"],
    ["JWT", "JSON Web Token (RFC 7519 Stateless Authentication)"],
    ["KPI", "Key Performance Indicator"],
    ["LLM", "Large Language Model"],
    ["MAE / RMSE", "Mean Absolute Error / Root Mean Squared Error"],
    ["MAPE", "Mean Absolute Percentage Error"],
    ["ML", "Machine Learning"],
    ["ORM", "Object-Relational Mapping (SQLAlchemy 2.0)"],
    ["PDF", "Portable Document Format"],
    ["RBAC", "Role-Based Access Control"],
    ["REST", "Representational State Transfer"],
    ["RFM", "Recency, Frequency, Monetary Value"],
    ["SPA", "Single-Page Application (React + Vite)"],
    ["SQL", "Structured Query Language"],
    ["XGBoost", "Extreme Gradient Boosting Regressor"],
]

COMPARISON_TABLE = [
    ["Capability", "Traditional Excel / Spreadsheets", "Enterprise BI (PowerBI / Tableau)", "InsightAI Platform"],
    ["Automated Dirty Data Cleaning", "Manual formulas required", "Requires PowerQuery / Prep setup", "Built-in one-step Pandas cleaner"],
    ["Column Role Auto-Detection", "None", "Partial manual schema mapping", "Automatic fuzzy & heuristic mapper"],
    ["Sales Forecasting (XGBoost / RF)", "Basic linear trendlines only", "Limited or paid add-ons", "4 ML models + 90% intervals"],
    ["RFM Customer Segmentation", "Manual clustering scripts", "Not native without Python/R bridge", "Built-in K-Means 5-tier RFM"],
    ["Isolation Forest Anomalies", "Manual threshold rules", "Enterprise tier add-on", "Automated Isolation Forest + Z-score"],
    ["Grounded AI Chat Assistant", "External copy-paste (hallucination risk)", "Paid Copilot license", "Ask InsightAI (zero-hallucination)"],
    ["Zero-Cost Cloud & PDF Export", "Static print export", "Per-user subscription fees", "Open-source + ReportLab PDF"],
]

HARDWARE_REQ = [
    ["Component", "Developer Requirement", "End User Requirement"],
    ["Processor", "Multi-core CPU (Intel Core i5 / Ryzen 5 or higher)", "Any modern desktop, laptop, or mobile CPU"],
    ["RAM", "8 GB or higher (recommended for ML & Docker)", "2 GB or higher (browser-based SPA)"],
    ["Storage", "10 GB free disk space (Python venv, Node, Docker)", "Cloud-hosted; local space only for CSV/PDF"],
    ["Network", "Broadband internet for packages & cloud deploy", "Standard Wi-Fi / 4G / 5G mobile connection"],
    ["Display", "1280x800 or higher resolution monitor", "Fully responsive across mobile, tablet & desktop"],
]

SOFTWARE_REQ = [
    ["Component", "Description", "Category"],
    ["Operating System", "Windows 11 / Ubuntu 24.04 LTS / macOS", "OS"],
    ["Frontend Stack", "React 18, TypeScript, Vite 6, Tailwind CSS, Recharts, Axios", "Frontend SPA"],
    ["Backend Framework", "Python 3.12+, FastAPI 0.115, Pydantic v2, Uvicorn", "Backend REST API"],
    ["Database & ORM", "PostgreSQL 16 (SQLite dev fallback), SQLAlchemy 2.0, Alembic", "Persistence"],
    ["Data & ML Stack", "Pandas 2.2, NumPy 2.2, Scikit-learn 1.6, XGBoost 2.1, SciPy", "Analytics & ML"],
    ["Async & Storage", "Celery 5.4, Redis 7, Boto3 (AWS S3), Local Filesystem", "Workers & Storage"],
    ["Reporting & Testing", "ReportLab 4.2, Matplotlib 3.10, Pytest 8.3, Vitest 2.1, Ruff", "PDF & QA"],
    ["DevOps & Hosting", "Docker, Docker Compose, GitHub Actions, Vercel, Render", "Deployment"],
]

FUNCTIONAL_REQ = [
    ["ID", "Requirement Description"],
    ["FR1", "Users must be able to register, log in, update profile, and authenticate via signed JWT tokens."],
    ["FR2", "The system must isolate datasets and reports per authenticated user (and allow Admin oversight)."],
    ["FR3", "Users must be able to upload CSV, XLS, and XLSX datasets (up to 50 MB) via drag-and-drop."],
    ["FR4", "The pipeline must validate extensions, clean duplicates, parse currency strings, and handle missing values."],
    ["FR5", "The system must auto-detect column types and business roles (revenue, profit, date, customer, product, quantity, category, region)."],
    ["FR6", "Users must be able to preview cleaned data, inspect a data quality report, and override column mappings."],
    ["FR7", "Users must be able to explore an instant 1,503-row demo dataset without manual file upload."],
    ["FR8", "The dashboard must dynamically compute 6 KPIs (Revenue, Sales, Profit, Orders, AOV, Customers) with period changes."],
    ["FR9", "Users must be able to filter dashboard charts by date range, category, region, and time granularity."],
    ["FR10", "The ML module must forecast next 7, 30, or 90 days using XGBoost, Random Forest, Linear Regression, or Moving Average."],
    ["FR11", "The segmentation engine must cluster customers via RFM + K-Means into VIP, Loyal, Potential, At-Risk, and Lost groups."],
    ["FR12", "The anomaly detector must identify unusual revenue drops/spikes using Isolation Forest (or statistical fallback)."],
    ["FR13", "The AI insights module must generate grounded insights via LLM or built-in rule-based fallback without fabricating numbers."],
    ["FR14", "Ask InsightAI must answer natural-language questions using a safe analytics query router and render inline charts."],
    ["FR15", "Users must be able to generate, list, and download executive PDF reports containing charts and recommendations."],
]

NFR_REQ = [
    ["ID", "Requirement Description", "Category"],
    ["NFR1", "API analytics endpoints must respond within sub-second latency for typical datasets (<50k rows); frontend uses lazy code splitting.", "Performance"],
    ["NFR2", "All AI insights and chatbot responses must be strictly grounded in Python-computed statistics with zero hallucinated numbers.", "Accuracy"],
    ["NFR3", "Passwords must use bcrypt salting/hashing; JWT tokens must verify user ownership on every dataset and report request.", "Security"],
    ["NFR4", "Uploaded files must undergo strict extension, non-empty, and size validation (50 MB max); arbitrary code execution is prohibited.", "Safety"],
    ["NFR5", "The web UI must support light/dark themes, loading skeletons, empty/error states, and mobile/tablet/desktop viewports.", "Usability"],
    ["NFR6", "The system must operate seamlessly with PostgreSQL/Redis in Docker or SQLite/eager execution during local development.", "Portability"],
]

USE_CASES = [
    ["Use Case", "Description", "Actor", "Pre-Condition", "Post-Condition"],
    ["Authenticate User", "Register account or sign in to obtain signed JWT.", "User, Admin", "Valid email & password.", "Access token issued; workspace loaded."],
    ["Upload & Clean", "Upload CSV/Excel; clean duplicates, nulls, and map roles.", "User", "Authenticated session.", "Cleaned file stored; quality report saved."],
    ["Explore Dashboard", "View KPI cards & 6 interactive charts with filters.", "User", "Completed dataset.", "Dynamic metrics & trends displayed."],
    ["Forecast Sales", "Run 7/30/90-day prediction using selected ML model.", "User", "Date & Revenue mapped.", "Forecast chart + MAE/RMSE/MAPE rendered."],
    ["Segment Customers", "Cluster customers via RFM features and K-Means.", "User", "Customer & Revenue mapped.", "Segments & scatter plot displayed."],
    ["Detect Anomalies", "Flag unexpected revenue spikes or drops with severity.", "User", "Revenue column mapped.", "Anomaly timeline & alerts displayed."],
    ["Ask InsightAI", "Ask natural-language questions over active dataset.", "User", "Active dataset selected.", "Verified answer & inline chart shown."],
    ["Export PDF Report", "Generate and download multi-section PDF report.", "User", "Completed dataset.", "PDF generated and streamed to browser."],
]

SCHEMA_TABLES = [
    ("users", [
        ["Field Name", "Data Type", "Constraints", "Description"],
        ["id", "Integer", "Primary Key, Indexed", "Unique user identifier"],
        ["name", "String(120)", "Not Null", "Full display name of user"],
        ["email", "String(255)", "Unique, Indexed, Not Null", "Normalized lowercase login email"],
        ["hashed_password", "String(255)", "Not Null", "Bcrypt salted password digest"],
        ["role", "String(32)", "Default 'user'", "RBAC role ('user' or 'admin')"],
        ["company", "String(120)", "Nullable", "Optional organization name"],
        ["created_at", "DateTime(TZ)", "Not Null", "UTC timestamp of account creation"],
    ]),
    ("datasets", [
        ["Field Name", "Data Type", "Constraints", "Description"],
        ["id", "Integer", "Primary Key, Indexed", "Unique dataset identifier"],
        ["user_id", "Integer", "FK -> users.id (CASCADE)", "Owner user foreign key"],
        ["name", "String(255)", "Not Null", "Human-readable dataset title"],
        ["original_filename", "String(255)", "Not Null", "Uploaded spreadsheet filename"],
        ["file_path", "String(512)", "Not Null", "Local or s3:// URI to raw upload"],
        ["cleaned_file_path", "String(512)", "Nullable", "Path to normalized cleaned CSV"],
        ["file_size", "Integer", "Default 0", "File size in bytes"],
        ["row_count", "Integer", "Default 0", "Cleaned record count"],
        ["column_count", "Integer", "Default 0", "Number of columns"],
        ["status", "String(32)", "Indexed, Default 'Uploaded'", "Uploaded | Processing | Completed | Failed"],
        ["quality_report", "JSON", "Nullable", "Completeness score, missing & duplicate stats"],
        ["is_demo", "Integer", "Default 0", "1 if provisioned demo dataset"],
        ["created_at / updated_at", "DateTime(TZ)", "Not Null", "Creation and last analysis timestamps"],
    ]),
    ("dataset_columns", [
        ["Field Name", "Data Type", "Constraints", "Description"],
        ["id", "Integer", "Primary Key, Indexed", "Column record identifier"],
        ["dataset_id", "Integer", "FK -> datasets.id (CASCADE)", "Parent dataset reference"],
        ["column_name", "String(255)", "Not Null", "Exact header string"],
        ["detected_type", "String(64)", "Not Null", "numerical | categorical | datetime | text"],
        ["detected_role", "String(64)", "Nullable, Composite Index", "revenue | profit | date | customer | product | quantity | category | region | order_id"],
        ["missing_count", "Integer", "Default 0", "Count of missing cells before imputation"],
        ["unique_count", "Integer", "Default 0", "Cardinality of distinct values"],
    ]),
    ("analytics_results & reports", [
        ["Table & Field", "Data Type", "Constraints", "Description"],
        ["analytics_results.id", "Integer", "Primary Key", "Cached analysis record ID"],
        ["analytics_results.dataset_id", "Integer", "FK -> datasets.id (CASCADE)", "Parent dataset reference"],
        ["analytics_results.analysis_type", "String(64)", "Composite Index", "overview | forecast_30 | segmentation | anomalies | insights"],
        ["analytics_results.results_json", "JSON", "Not Null", "Serialized output dictionary"],
        ["reports.id", "Integer", "Primary Key", "Generated report identifier"],
        ["reports.user_id / dataset_id", "Integer", "FK -> users.id / datasets.id", "Report owner and source dataset"],
        ["reports.title / report_path", "String", "Not Null", "Report title and Local/S3 PDF URI"],
        ["reports.status / created_at", "String / DateTime", "Not Null", "Report status and UTC generation time"],
    ]),
]

TECH_JUSTIFICATION = [
    ["Tool / Technology", "Role in InsightAI", "Justification for Use"],
    ["React 18 & TypeScript", "Component-based SPA UI & static typing", "Enforces type-safe API models, fast rendering, and modular page splitting."],
    ["Tailwind CSS & Recharts", "Styling system & interactive SVG charts", "Enables responsive dark/light SaaS design and rich interactive tooltips/legends."],
    ["Python 3.12+ & FastAPI", "Backend REST API & OpenAPI docs", "High-performance async framework with automatic Pydantic v2 request/response validation."],
    ["PostgreSQL & SQLAlchemy 2", "Relational persistence & ORM", "Reliable ACID transactions, relational foreign keys, and Alembic schema migrations."],
    ["Pandas & NumPy", "Ingestion, cleaning & KPI calculations", "Vectorized processing for currency parsing, deduplication, and date/group aggregations."],
    ["Scikit-learn & XGBoost", "Forecasting, K-Means & Isolation Forest", "Industry-standard ML algorithms for regression forecasting, RFM clustering, and anomaly detection."],
    ["Celery & Redis", "Distributed background job execution", "Offloads heavy dataset analysis from HTTP request workers with eager fallback for local runs."],
    ["ReportLab & Matplotlib", "Executive PDF & embedded chart export", "Generates clean multi-section vector PDF documents with high-DPI revenue and product plots."],
    ["Docker & GitHub Actions", "Containerization & automated CI/CD", "Ensures reproducible builds and automated Ruff, Pytest, Vitest, and Docker checks."],
    ["Vercel, Render & AWS S3", "Cloud hosting & object storage", "Provides HTTPS global CDN frontend, managed PostgreSQL/FastAPI hosting, and scalable file storage."],
]

UNIT_TESTS = [
    ["Test ID", "Module Tested", "Input / Setup", "Expected Result", "Actual Result", "Status"],
    ["UTC-001", "Health Endpoint", "GET /health via FastAPI TestClient", "HTTP 200 with healthy status JSON", "Returned HTTP 200 healthy", "Pass"],
    ["UTC-002", "Auth & Isolation", "Register, login, duplicate email, unauth /datasets", "JWT issued; 400 on dup; 401 unauth", "All status assertions passed", "Pass"],
    ["UTC-003", "Filename Validation", "Valid .csv/.xlsx/.xls & invalid .py/.exe", "Valid extensions pass; ValueError on bad", "Raised ValueError as expected", "Pass"],
    ["UTC-004", "Currency & Cleaning", "Messy CSV with $ currency, nulls & duplicate row", "1 duplicate dropped; roles mapped", "Cleaned rows=2; all roles matched", "Pass"],
    ["UTC-005", "Analytics Filters", "3-row DataFrame filtered by category=Software", "Filtered revenue=1000.0, orders=2", "Exact KPI values computed", "Pass"],
    ["UTC-006", "Frontend Formatters", "Vitest formatCurrency(1250), formatBytes(2048)", "Returns $1,250 and 2.0 KB", "2/2 assertions passed", "Pass"],
    ["UTC-007", "API Error Extractor", "Vitest getErrorMessage on AxiosError & Error", "Extracts detail string and Error message", "2/2 assertions passed", "Pass"],
    ["UTC-008", "Ruff Static Lint", "ruff check app tests across backend", "Zero syntax, import, or unused var errors", "All checks passed", "Pass"],
]

INTEGRATION_TESTS = [
    ["Test ID", "Workflow Tested", "Procedure", "Expected Result", "Actual Result", "Status"],
    ["ITC-001", "Dataset Lifecycle", "Upload CSV, preview rows, rename, check 403 isolation, delete", "201, 200, 200, 403, 204 statuses", "All assertions passed", "Pass"],
    ["ITC-002", "Demo & Analytics", "POST /datasets/demo -> GET overview, revenue, products, regions", "1,503 rows processed; KPIs > 0", "All 5 analytics endpoints 200", "Pass"],
    ["ITC-003", "Forecast Models", "POST /forecast/{id} across all 4 models (30d)", "30 forecast rows + MAE/RMSE/MAPE", "All 4 models returned 200", "Pass"],
    ["ITC-004", "RFM Segmentation", "POST /segmentation/{id} on 65 customers", ">=3 ranked RFM segments + points", "5 customer segments returned 200", "Pass"],
    ["ITC-005", "Anomaly Detection", "POST /anomalies/{id} with contamination=0.05", ">=1 flagged anomaly + timeline", "Anomalies & timeline returned 200", "Pass"],
    ["ITC-006", "AI Insights & Chat", "POST /insights/{id} & POST /chat/{id} question", "Executive summary, recs & grounded answer", "Verified metrics returned 200", "Pass"],
    ["ITC-007", "PDF Report Export", "POST /reports/{id} -> GET /reports/{id}/download", "HTTP 200 application/pdf (%PDF header)", "Valid multi-page PDF generated", "Pass"],
    ["ITC-008", "Live Cloud Deploy", "Render /health, /docs & Vercel production domain", "HTTP 200 on both frontend & backend", "All live probes returned 200", "Pass"],
]

ENV_CONFIG = [
    ["Variable", "Default / Example", "Purpose"],
    ["DATABASE_URL", "postgresql+psycopg2://insightai:...@postgres:5432/insightai", "Database connection URI (auto-normalizes postgres://)"],
    ["SECRET_KEY", "64-char cryptographic secret", "Signs and verifies HS256 JWT tokens"],
    ["CELERY_TASK_ALWAYS_EAGER", "true (local/Render) / false (Docker)", "Toggles Redis Celery worker vs synchronous task execution"],
    ["STORAGE_BACKEND", "local | s3", "Switches between local disk and AWS S3 storage"],
    ["AWS_S3_BUCKET / AWS_REGION", "insightai-datasets / us-east-1", "Target S3 bucket and AWS region when STORAGE_BACKEND=s3"],
    ["LLM_PROVIDER / LLM_API_KEY", "none | openai | anthropic | gemini", "Configures external LLM or rule-based fallback insights"],
    ["MAX_UPLOAD_SIZE_MB", "50", "Maximum allowed uploaded spreadsheet file size"],
    ["RATE_LIMIT_PER_MINUTE", "120", "Per-IP sliding-window API request limit"],
    ["VITE_API_URL", "https://insightai-backend-xcbq.onrender.com/api", "Frontend API base URL baked into Vite production bundle"],
]

LOG_BOOK = [
    ["Week / Phase", "Focus Area", "Discussion & Technical Tasks Assigned", "Guide Remarks & Sign"],
    ["Week 1–2\n(Synopsis)", "Problem Discovery & Tech Stack Finalization", "Finalized 'InsightAI – AI-Powered Business Intelligence Platform' scope, multi-tenant workspace requirements, and core FastAPI + React 18 + PostgreSQL + ML stack.", "Topic & scope approved; proceed to deep literature review."],
    ["Week 3–4\n(Req. Engg.)", "Feasibility, SRS & Database Modeling", "Documented 15 functional and 6 non-functional requirements, designed 5 normalized SQLAlchemy tables, and specified 22 OpenAPI REST routes.", "Schema & feasibility sound; begin UI wireframes & API contracts."],
    ["Week 5–6\n(Architecture)", "DFDs, Sequence Flows & Auth Foundation", "Designed Level 0/1 DFDs, E-R diagrams, JWT HS256 bearer authentication, Passlib bcrypt salting, and StorageService local/S3 file abstraction.", "Architecture verified; implement resilient upload cleaning next."],
    ["Week 7–8\n(Ingestion)", "Automated CSV/XLSX Cleaning & Role Mapping", "Implemented DataProcessor duplicate removal, currency/date sanitization, median null imputation, quality scoring, and 9-role semantic keyword heuristics.", "Verified 99.11% cleaning score on messy CSV fixtures."],
    ["Week 9–10\n(Analytics)", "AnalyticsEngine & Interactive Dashboard UI", "Engineered dynamic category, region, and date filters powering 6 executive KPI cards, period deltas, and Recharts trend/product/geographic visuals.", "KPI math reconciled accurately against $2.35M demo totals."],
    ["Week 11–12\n(ML Engine)", "Forecasting, RFM K-Means & Anomalies", "Built XGBoost, Random Forest, Linear Regression, and Moving Average forecasters (7/30/90d + 90% intervals), 5-tier K-Means RFM, and Isolation Forest.", "Good multi-model benchmark comparison; refine confidence bounds."],
    ["Week 13–14\n(AI & PDF)", "Grounded Ask InsightAI & ReportLab PDFs", "Implemented aggregation-grounded Ask InsightAI intent router eliminating numeric hallucinations plus automated Matplotlib + ReportLab executive PDF exports.", "Zero-hallucination citation grounding confirmed in review."],
    ["Week 15–16\n(QA & Cloud)", "Automated Testing, Docker & Live Deploy", "Passed 7 Pytest backend + 4 Vitest frontend tests, added lazy route code-splitting + Render warmup ping, deployed Vercel/Render, finalized thesis.", "Live platform & 55+ page report approved for submission."],
]

USER_MANUAL = [
    ["Action", "Steps / URL / Command", "Expected Outcome"],
    ["Open Live Web App", "Visit https://insight-ai-opal-five.vercel.app in Chrome or mobile browser.", "Loads InsightAI Landing Page."],
    ["1-Click Demo", "Click Sign In -> 1-Click Demo Workspace (No Setup Needed).", "Loads 1,503-row demo dataset & KPIs."],
    ["Upload Own Data", "Open Upload Data -> drag CSV/XLS/XLSX -> review quality score & mappings.", "Cleans data & updates dashboard."],
    ["Explore Forecasts", "Open Forecasting -> choose XGBoost / Random Forest / Linear / MA & horizon.", "Renders prediction chart + bounds."],
    ["Customer Segments", "Open Segmentation -> inspect VIP, Loyal, Potential, At-Risk & Lost cohorts.", "Shows segment metrics & scatter plot."],
    ["Anomaly Detection", "Open Anomalies -> adjust sensitivity (3%, 5%, 10%) to inspect alerts.", "Displays timeline & severity cards."],
    ["Ask InsightAI", "Open Ask InsightAI -> type question or tap suggested prompt.", "Returns verified answer & chart."],
    ["Download PDF Report", "Open Reports -> enter title -> Generate PDF Report -> Download PDF.", "Downloads executive PDF report."],
    ["Local Docker Run", "cd InsightAI && cp .env.example .env && docker compose up -d --build", "Starts Postgres, Redis, API, Worker, UI."],
]

GIT_HISTORY = [
    ["Commit", "Date", "Contributor", "Commit Message"],
    ["e64cb22", "2026-11-30", "Hiral Shah", "Initial commit: InsightAI AI-Powered Business Intelligence Platform"],
    ["6dd21e6", "2026-11-30", "Arham Mehta", "docs: add team contributing guide and PR template"],
    ["3763fa7", "2026-11-30", "Hariom Patidar", "test(backend): add unit tests for data processor and analytics engine"],
    ["297909d", "2026-11-30", "Divyanshu Patil", "test(frontend): add unit tests for API error handling"],
    ["fef3feb", "2026-11-30", "Hiral Shah", "docs: add REST API reference guide"],
    ["7a4b362", "2026-11-30", "Hariom Patidar", "chore(deploy): add Render blueprint, Vercel SPA config, and Postgres URL support"],
    ["b739552", "2026-11-30", "Arham Mehta", "docs: add live deployment links to README"],
    ["7c16f17", "2026-11-30", "Divyanshu Patil", "docs: add live app screenshots to README and fix auth UI punctuation"],
    ["99a957f", "2026-11-30", "Arham Mehta", "perf(frontend): add route code-splitting and automatic backend warmup ping"],
    ["fa67ffb", "2026-11-30", "Hiral Shah", "docs: add complete 30-page B.Tech project report PDF with diagrams and tables"],
    ["b9c1d69", "2026-11-30", "Divyanshu Patil", "docs: expand InsightAI B.Tech project report PDF to 52 pages with ML plots & API spec"],
    ["8bc7b38", "2026-11-30", "Arham Mehta", "docs(appendix): expand project mentor log book to 8 detailed weekly milestone boxes"],
    ["4f42811", "2026-11-30", "Divyanshu Patil", "docs(report): add configurable table padding and update Appendix A-D table index"],
    ["fe06318", "2026-11-30", "Hariom Patidar", "docs(appendix): structure Appendices A-D with full-page 8-box log book and commit trail"],
    ["9a2586f", "2026-11-30", "Hiral Shah", "docs(appendix): align Appendix D version history table heading with team commit audit"],
    ["285982a", "2026-11-30", "Arham Mehta", "docs: order team names alphabetically and set supervisor & examiners on approval form"],
    ["7dc527a", "2026-11-30", "Divyanshu Patil", "docs(ppt): add modern colorful InsightAI Showcase Deck with live screenshots and ML plots"],
    ["38ad41b", "2026-11-30", "Arham Mehta", "docs(synopsis): add 10-page InsightAI Synopsis PDF following Acropolis IT formatting rules"],
    ["11e65da", "2026-12-03", "Hiral Shah", "docs(diagrams): redesign UML Use Case, Sequence, Class, Level 0/1 DFD, and ER diagrams"],
    ["289f04f", "2026-12-03", "Hariom Patidar", "Format major project report to official 8-chapter standard with larger diagrams and appendices"],
    ["1bf9dfd", "2026-12-03", "Divyanshu Patil", "Enlarge all UML, DFD, E-R, architecture diagrams and internal typography in report"],
    ["b9aaacd", "2026-12-05", "Hiral Shah", "Add Chen E-R diagram and Level 0 DFD before Level 1 DFD in report"],
]

API_ENDPOINTS = [['Method & Endpoint', 'Auth', 'Description'], ['POST /api/auth/register', 'Public', 'Register new user account and issue signed JWT token'], ['POST /api/auth/login', 'Public', 'Authenticate email/password and return JWT access token'], ['GET / PATCH /api/auth/me', 'JWT', 'Retrieve or update authenticated user profile'], ['POST /api/auth/forgot-password', 'Public', 'Dispatch password reset acknowledgement'], ['POST /api/datasets/upload', 'JWT', 'Upload CSV/XLS/XLSX, clean records, detect roles & store metadata'], ['POST /api/datasets/demo', 'JWT', 'Provision 1,503-row retail & SaaS demo dataset for instant exploration'], ['GET /api/datasets & /{id}', 'JWT', 'List user datasets or retrieve schema and quality report'], ['GET /api/datasets/{id}/preview', 'JWT', 'Preview cleaned rows, column statistics, and quality score'], ['PATCH / DELETE /api/datasets/{id}', 'JWT', 'Rename dataset, override column mappings, or delete dataset'], ['POST /api/datasets/{id}/reanalyze', 'JWT', 'Trigger full background/sync re-analysis of dataset'], ['GET /api/analytics/{id}/overview', 'JWT', 'Compute 6 KPIs + all charts with date/category/region filters'], ['GET /api/analytics/{id}/revenue', 'JWT', 'Return daily, monthly, or yearly revenue, profit & order series'], ['GET /api/analytics/{id}/products', 'JWT', 'Top & bottom products plus category breakdown'], ['GET /api/analytics/{id}/customers', 'JWT', 'Top customers, purchase frequency & monthly customer growth'], ['GET /api/analytics/{id}/regions', 'JWT', 'Geographic sales & revenue share breakdown'], ['POST /api/forecast/{id}', 'JWT', 'Run 7/30/90-day forecast (XGBoost, RF, Linear, Moving Avg)'], ['POST /api/segmentation/{id}', 'JWT', 'Execute K-Means RFM customer clustering'], ['POST /api/anomalies/{id}', 'JWT', 'Detect revenue anomalies via Isolation Forest / Z-score'], ['POST /api/insights/{id}', 'JWT', 'Generate grounded AI executive summary & recommendations'], ['POST /api/chat/{id}', 'JWT', 'Ask InsightAI safe natural-language analytics query'], ['POST /api/reports/{id}', 'JWT', 'Generate multi-section ReportLab + Matplotlib PDF report'], ['GET /api/reports & /{id}/download', 'JWT', 'List generated reports and stream downloadable PDF binary']]

RFM_DEMO_TABLE = [['Segment', 'Customers', 'Share (%)', 'Avg Order Value', 'Avg Frequency', 'Total Revenue'], ['VIP Customers', '10', '15.38%', '$2,179.87', '47.0', '$1,027,884.95'], ['Loyal Customers', '18', '27.69%', '$1,240.47', '27.7', '$610,802.98'], ['Potential Customers', '8', '12.31%', '$1,291.95', '27.9', '$290,350.01'], ['At-Risk Customers', '18', '27.69%', '$1,367.27', '8.6', '$211,079.97'], ['Lost Customers', '11', '16.92%', '$1,339.14', '14.3', '$207,851.32']]


FORECAST_MODEL_TABLE = [
    ["Model Type", "MAE ($)", "RMSE ($)", "MAPE (%)", "30-Day Projection", "Runtime (ms)"],
    ["XGBoost Regressor", "$5,839.18", "$7,187.09", "49.47%", "$507,520.56 (-1.38%)", "499.1 ms"],
    ["Random Forest Regressor", "$5,315.46", "$6,584.56", "41.24%", "$530,112.27 (+3.01%)", "416.3 ms"],
    ["Linear Regression", "$6,179.47", "$7,685.41", "35.85%", "$494,947.29 (-3.82%)", "26.8 ms"],
    ["Moving Average Baseline", "$5,529.81", "$6,553.00", "39.96%", "$468,624.29 (-8.93%)", "19.2 ms"],
]

BENCHMARK_TABLE = [
    ["Pipeline Stage", "Test Dataset / Workload", "Execution Time", "Observed Output / Quality"],
    ["Data Cleaning & Role Mapping", "retail_sales_demo.csv (1,503 rows)", "23.8 ms", "100.0% completeness, 9 roles"],
    ["Dirty Spreadsheet Remediation", "ecommerce_orders_messy.csv (225 rows)", "11.7 ms", "5 dupes dropped, 16 nulls fixed (99.11%)"],
    ["KPI & Chart Aggregation", "AnalyticsEngine.compute_overview()", "65.0 ms", "6 KPIs ($2.35M rev, 52.09% margin)"],
    ["K-Means RFM Segmentation", "65 unique customer accounts (k=5)", "506.2 ms", "5 cohorts (VIP to Lost) + scatter"],
    ["Anomaly Detection", "Isolation Forest + Z-score (5% contam.)", "286.0 ms", "9 anomalous days flagged & ranked"],
    ["Executive Narrative Insights", "generate_business_insights()", "1,057.8 ms", "5 cited strategic recommendations"],
    ["Ask InsightAI Query", "Natural-language revenue lookup", "494.6 ms", "Grounded product + $608,065.18 total"],
]


RISK_MITIGATION_TABLE = [
    ["Risk ID & Category", "Potential Failure / Threat", "Likelihood / Impact", "Concrete Mitigation Implemented in InsightAI"],
    ["RSK-01 (Data Hygiene)", "Malformed CSV currencies, BOM headers, duplicate rows, or missing numeric entries.", "High / High", "DataProcessor normalizes snake_case headers, strips currency symbols, deduplicates records, and median-imputes nulls."],
    ["RSK-02 (LLM Hallucination)", "External language model inventing inaccurate revenue sums or margins.", "Medium / Critical", "Aggregation-first compute_grounded_context() evaluates exact Pandas scalars before formatting narrative answers."],
    ["RSK-03 (Cold-Start Latency)", "Free-tier Render web worker hibernating during idle intervals causing slow logins.", "High / Medium", "Frontend mounts useBackendWarmup() on public routes to fire asynchronous /health wakeups plus lazy bundle splitting."],
    ["RSK-04 (Cross-Tenant Leak)", "Authenticated user attempting ID enumeration on /api/datasets/{id} routes.", "Low / Critical", "Every route verifies current_user via HS256 JWT and filters SQL queries strictly by dataset.user_id ownership."],
    ["RSK-05 (Sparse Upload Crash)", "Small CSV upload (<14 days) triggering division-by-zero or empty forecast array.", "Medium / Medium", "AnalyticsEngine & ML modules enforce divide-by-zero guards and graceful baseline fallbacks."],
]

DATASET_TABLE = [
    ["Sample Dataset File", "Format & Rows", "Dimensions / Columns", "Measured Purpose & Verified Quality Outcome"],
    ["retail_sales_demo.csv", "CSV (1,503 rows)", "9 cols (order_id, order_date, customer_id, product_name, category, region, quantity, revenue, profit)", "Pre-loaded demo workspace ($2,347,969.23 revenue, 52.09% profit margin, 65 buyers); 100.0% completeness in 23.8 ms."],
    ["ecommerce_orders_messy.csv", "CSV (225 raw rows)", "8 cols (transaction_date, client_id, item_name, department, territory, qty, total_amount, net_profit)", "Stress fixture testing messy currencies, 5 duplicate orders & 16 nulls -> cleaned to 220 valid rows (99.11%) in 11.7 ms."],
    ["saas_subscriptions_sample.xlsx", "Excel XLSX (180 rows)", "Multi-sheet Excel subscription billing, MRR & plan tiers", "Verifies OpenPyXL XLSX parsing, synonym role detection, and recurring cohort metrics."],
]
