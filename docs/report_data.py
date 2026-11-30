ABBREVIATIONS = [
    ["Abbreviation", "Description"],
    ["AI", "Artificial Intelligence"],
    ["BI", "Business Intelligence"],
    ["API", "Application Programming Interface"],
    ["REST", "Representational State Transfer"],
    ["JWT", "JSON Web Token"],
    ["RBAC", "Role-Based Access Control"],
    ["ORM", "Object-Relational Mapping"],
    ["ML", "Machine Learning"],
    ["RFM", "Recency, Frequency, Monetary Value"],
    ["XGBoost", "Extreme Gradient Boosting"],
    ["KPI", "Key Performance Indicator"],
    ["MAE / RMSE / MAPE", "Mean Absolute Error / Root Mean Squared Error / Mean Absolute Percentage Error"],
    ["CSV / XLSX", "Comma-Separated Values / Office Open XML Spreadsheet"],
    ["CORS", "Cross-Origin Resource Sharing"],
    ["DFD / ER", "Data Flow Diagram / Entity-Relationship"],
    ["CI/CD", "Continuous Integration / Continuous Deployment"],
    ["AWS S3 / EC2", "Amazon Web Services Simple Storage Service / Elastic Compute Cloud"],
]

HARDWARE_REQ = [
    ["Component", "Developer Requirement", "End User Requirement"],
    ["Processor", "Multi-core CPU (Intel Core i5 / Ryzen 5 or higher)", "Any modern desktop or mobile CPU"],
    ["RAM", "8 GB or higher (recommended for ML & Docker)", "2 GB or higher (browser-based)"],
    ["Storage", "10 GB free disk space (Python venv, Node, Docker)", "Cloud-hosted; local disk only for CSV/PDF"],
    ["Network", "Broadband internet for package & cloud deploy", "Standard Wi-Fi / 4G mobile data"],
    ["Display", "1280x800 or higher monitor", "Responsive (Desktop, Tablet, Mobile)"],
]

SOFTWARE_REQ = [
    ["Component", "Description", "Category"],
    ["Operating System", "Windows 11 / Ubuntu 24.04 LTS / macOS", "OS"],
    ["Frontend Stack", "React 18, TypeScript, Vite 6, Tailwind CSS, Recharts, Axios", "Frontend SPA"],
    ["Backend Framework", "Python 3.12+, FastAPI 0.115, Pydantic v2, Uvicorn", "Backend REST API"],
    ["Database & ORM", "PostgreSQL 16 (SQLite dev fallback), SQLAlchemy 2.0, Alembic", "Persistence"],
    ["Data & ML Stack", "Pandas, NumPy, Scikit-learn, XGBoost, SciPy", "Analytics & ML"],
    ["Async & Storage", "Celery 5.4, Redis 7, Boto3 (AWS S3), Local FS", "Workers & Storage"],
    ["Reporting & Testing", "ReportLab, Matplotlib, Pytest, Vitest, Ruff", "PDF & QA"],
    ["DevOps & Hosting", "Docker, Docker Compose, GitHub Actions, Vercel, Render", "Deployment"],
]

FUNCTIONAL_REQ = [
    ["ID", "Requirement Description"],
    ["FR1", "Users must be able to register, log in, update profile, and authenticate via JWT tokens."],
    ["FR2", "The system must isolate datasets and reports per authenticated user (and allow Admin oversight)."],
    ["FR3", "Users must be able to upload CSV, XLS, and XLSX datasets (up to 50 MB) via drag-and-drop."],
    ["FR4", "The pipeline must validate extensions, clean duplicates, parse currency strings, and handle missing values."],
    ["FR5", "The system must auto-detect column types and business roles (revenue, profit, date, customer, product, quantity, category, region)."],
    ["FR6", "Users must be able to preview cleaned data, view a data quality report, and override column mappings."],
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

UNIT_TESTS = [
    ["Test ID", "Module Tested", "Input / Setup", "Expected Result", "Actual Result", "Status"],
    ["UTC-001", "Health Endpoint", "GET /health via FastAPI TestClient", "HTTP 200 with healthy status JSON", "Returned HTTP 200 healthy", "Pass"],
    ["UTC-002", "Auth & Isolation", "Register, login, duplicate email, unauth /datasets", "JWT issued; 400 on dup; 401 unauth", "All status assertions passed", "Pass"],
    ["UTC-003", "Filename Validation", "Valid .csv/.xlsx/.xls & invalid .py/.exe", "Valid extensions pass; ValueError on bad", "Raised ValueError as expected", "Pass"],
    ["UTC-004", "Data Cleaning & Roles", "Messy CSV with $ currency, nulls & duplicate row", "1 duplicate dropped; roles mapped", "Cleaned rows=2; all roles matched", "Pass"],
    ["UTC-005", "Analytics Filters", "3-row DataFrame filtered by category=Software", "Filtered revenue=1000.0, orders=2", "Exact KPI values computed", "Pass"],
    ["UTC-006", "Frontend Utils & API", "Vitest on formatters.ts & api.ts getErrorMessage", "Formatted $1.50M, 2.0 KB, detail text", "4/4 Vitest cases passed", "Pass"],
]

INTEGRATION_TESTS = [
    ["Test ID", "Workflow Tested", "Procedure", "Expected Result", "Actual Result", "Status"],
    ["ITC-001", "Dataset Lifecycle", "Upload CSV, preview rows, rename, check 403 isolation, delete", "201, 200, 200, 403, 204 statuses", "All assertions passed", "Pass"],
    ["ITC-002", "Demo & Analytics", "POST /datasets/demo -> GET overview, revenue, products, regions", "1,503 rows processed; KPIs > 0", "All 5 analytics endpoints 200", "Pass"],
    ["ITC-003", "ML Suite End-to-End", "Run all 4 forecast models, K-Means segmentation, Isolation Forest", "30 forecast points, >=3 segments, anomalies", "All ML endpoints returned 200", "Pass"],
    ["ITC-004", "AI Insights & Chat", "POST /insights/{id} & POST /chat/{id} question", "Executive summary, recs & grounded answer", "Verified metrics returned 200", "Pass"],
    ["ITC-005", "PDF Report Export", "POST /reports/{id} -> GET /reports/{id}/download", "HTTP 200 application/pdf (%PDF header)", "Valid multi-page PDF generated", "Pass"],
    ["ITC-006", "Live Cloud Deploy", "Render /health & Vercel production URL check", "HTTP 200 on both frontend & backend", "Both live URLs returned 200", "Pass"],
]

DB_API_SUMMARY = [
    ["Table / Resource", "Key Columns / Endpoints", "Purpose"],
    ["users", "id, name, email (unique), hashed_password, role, company, created_at", "Stores user credentials and RBAC roles"],
    ["datasets", "id, user_id (FK), name, file_path, cleaned_file_path, row_count, status, quality_report", "Tracks uploaded files & processing status"],
    ["dataset_columns", "id, dataset_id (FK), column_name, detected_type, detected_role, missing_count", "Stores auto-detected & user-mapped schema"],
    ["analytics_results", "id, dataset_id (FK), analysis_type, results_json, created_at", "Caches overview, forecast, RFM, anomaly JSON"],
    ["reports", "id, user_id (FK), dataset_id (FK), title, report_path, status, created_at", "Stores generated PDF report references"],
    ["REST API Routes", "/api/auth/*, /api/datasets/*, /api/analytics/*, /api/forecast/*, /api/segmentation/*, /api/anomalies/*, /api/insights/*, /api/chat/*, /api/reports/*", "22 documented endpoints under FastAPI OpenAPI"],
]

LOG_BOOK = [
    ["Phase / Week", "Focus Area", "Discussion & Tasks Completed", "Review Status"],
    ["Week 1-2", "Topic Finalization & Synopsis", "Finalized InsightAI scope, SaaS architecture, and FastAPI + React + ML stack.", "Scope Approved"],
    ["Week 3-4", "Requirement Engineering", "Defined FR1-FR15, NFRs, PostgreSQL ER schema, and API contracts.", "Design Verified"],
    ["Week 5-6", "Backend & Ingestion Pipeline", "Built JWT auth, file validation, Pandas cleaning, role auto-detection, and Alembic schema.", "Unit Tested"],
    ["Week 7-8", "Analytics & ML Suite", "Implemented AnalyticsEngine, 4 forecasting models, K-Means RFM, and Isolation Forest.", "Verified on Demo Data"],
    ["Week 9-10", "AI Insights, Chat & PDF Reports", "Built grounded LLM + rule-based fallback, Ask InsightAI router, and ReportLab PDF export.", "Integration Tested"],
    ["Week 11-12", "Frontend UI, CI/CD & Cloud Deploy", "Polished dark/purple UI, Docker Compose, GitHub Actions, Render + Vercel live deployment.", "Live & Submitted"],
]

USER_MANUAL = [
    ["Action", "Steps / URL / Command", "Expected Outcome"],
    ["Open Live Web App", "Visit https://insight-ai-opal-five.vercel.app in Chrome or mobile browser.", "Loads InsightAI Landing Page."],
    ["1-Click Demo", "Click Sign In -> 1-Click Demo Workspace (No Setup Needed).", "Loads 1,503-row demo dataset & KPIs."],
    ["Upload Own Data", "Open Upload Data -> drag CSV/XLS/XLSX -> review quality score & mappings.", "Cleans data & updates dashboard."],
    ["Forecast & ML", "Navigate to Forecasting, Segmentation, or Anomalies from sidebar.", "Displays ML predictions & charts."],
    ["Ask InsightAI", "Open Ask InsightAI -> type question or click suggested prompt.", "Returns verified metrics & chart."],
    ["Download Report", "Open Reports -> enter title -> Generate PDF Report -> Download PDF.", "Downloads executive PDF report."],
    ["Local Docker Run", "cd InsightAI && cp .env.example .env && docker compose up -d --build", "Starts Postgres, Redis, API, Worker, UI."],
]

GIT_HISTORY = [
    ["Commit", "Date", "Author", "Commit Message"],
    ["e64cb22", "2026-11-30", "hiral1609", "Initial commit: InsightAI AI-Powered Business Intelligence Platform"],
    ["6dd21e6", "2026-11-30", "hiral1609", "docs: add team contributing guide and PR template"],
    ["3763fa7", "2026-11-30", "hiral1609", "test(backend): add unit tests for data processor and analytics engine"],
    ["297909d", "2026-11-30", "hiral1609", "test(frontend): add unit tests for API error handling"],
    ["fef3feb", "2026-11-30", "hiral1609", "docs: add REST API reference guide"],
    ["7a4b362", "2026-11-30", "hiral1609", "chore(deploy): add Render blueprint, Vercel SPA config, and Postgres URL support"],
    ["b739552", "2026-11-30", "hiral1609", "docs: add live deployment links to README"],
    ["7c16f17", "2026-11-30", "hiral1609", "docs: add live app screenshots to README and fix auth UI punctuation"],
    ["4550e4f", "2026-11-30", "hiral1609", "docs: add project team members and clean production URL to README"],
    ["99a957f", "2026-11-30", "hiral1609", "perf(frontend): add route code-splitting and automatic backend warmup ping"],
]
