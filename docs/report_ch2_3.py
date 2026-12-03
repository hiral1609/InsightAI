from pathlib import Path
from reportlab.lib.units import inch
from reportlab.platypus import Image, PageBreak, Paragraph, Spacer
from report_data import (
    API_ENDPOINTS, FUNCTIONAL_REQ, HARDWARE_REQ, NFR_REQ, SCHEMA_TABLES, SOFTWARE_REQ, USE_CASES,
)

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "report_assets"


def add_figure(story, img_path: Path, caption: str, styles, width=6.1 * inch, height=3.05 * inch):
    if img_path.exists():
        img = Image(str(img_path), width=width, height=height, kind="proportional")
        img.hAlign = "CENTER"
        story.append(Spacer(1, 5))
        story.append(img)
        story.append(Paragraph(caption, styles["Caption"]))


def append_ch2_3(story, styles, make_table):
    # ==================== CHAPTER 2 ====================
    story.append(PageBreak())
    story.append(Paragraph("Chapter 2: REQUIREMENT ENGINEERING", styles["ChapterTitle"]))
    story.append(Paragraph(
        "Requirement engineering establishes the formal technical boundaries, feasibility benchmarks, and verifiable "
        "functional and non-functional contracts that govern system design, schema normalization, ML modeling, and "
        "verification testing. In data-intensive analytics applications, rigorous upfront elicitation prevents silent "
        "data corruption, cross-tenant information leaks, and frontend latency regressions.",
        styles["Body"],
    ))

    story.append(Paragraph("2.1 Detailed Feasibility Study", styles["SectionHeading"]))
    story.append(Paragraph(
        "Before committing engineering effort to application scaffolding and machine learning integration, a comprehensive "
        "three-pillar feasibility evaluation was conducted across technical maturity, economic sustainability, and "
        "operational usability.",
        styles["Body"],
    ))
    story.append(Paragraph("2.1.1 Technical Feasibility", styles["SubHeading"]))
    story.append(Paragraph(
        "InsightAI is constructed entirely atop mature, production-hardened open-source ecosystems with strong type "
        "safety and asynchronous execution guarantees. On the backend, Python 3.12+ paired with FastAPI 0.115 delivers "
        "high-throughput ASGI concurrency, automatic OpenAPI documentation, and Pydantic v2 payload validation. "
        "Pandas 2.2 and NumPy 2.2 provide vectorized tabular processing capable of cleaning thousands of rows in tens "
        "of milliseconds, while Scikit-learn 1.6 and XGBoost 2.1 supply battle-tested tree ensembles, K-Means clustering, "
        "and Isolation Forest anomaly estimators. On the client tier, React 18, TypeScript, Vite 6, Tailwind CSS, and "
        "Recharts compile into static edge-cached assets with zero runtime dependencies. SQLAlchemy 2.0 abstracts "
        "PostgreSQL 16 (with automatic SQLite fallback for zero-config local evaluation), confirming full technical feasibility.",
        styles["Body"],
    ))
    story.append(Paragraph("2.1.2 Economic Feasibility", styles["SubHeading"]))
    story.append(Paragraph(
        "All core libraries—FastAPI, React, Tailwind CSS, Pandas, Scikit-learn, XGBoost, ReportLab, Matplotlib, "
        "PostgreSQL, and Redis—carry permissive open-source licenses (MIT, BSD, or Apache 2.0), eliminating recurring "
        "per-developer SDK licensing fees. Furthermore, containerized deployment on Render cloud web services paired with "
        "Vercel static CDN hosting enables zero-cost academic demonstration and low-cost startup scaling. Even if optional "
        "external LLM API keys are omitted, the deterministic local grounded reasoning engine operates at zero marginal cost.",
        styles["Body"],
    ))
    story.append(Paragraph("2.1.3 Operational &amp; Schedule Feasibility", styles["SubHeading"]))
    story.append(Paragraph(
        "Operational feasibility focuses on whether non-technical business managers can extract reliable decisions "
        "without specialized SQL or Python skills. InsightAI eliminates command-line configuration through a web-native "
        "drag-and-drop upload workflow, automated header detection, pre-configured sample datasets (including an instant "
        "1,503-row retail demo workspace), and guided plain-English prompts in Ask InsightAI. Development followed an "
        "agile iterative schedule tracked weekly via GitHub commits and faculty guide reviews.",
        styles["Body"],
    ))

    story.append(Paragraph("2.2 Requirement Collection, Elicitation &amp; Analysis", styles["SectionHeading"]))
    story.append(Paragraph(
        "Requirements were elicited by auditing real-world messy spreadsheet patterns (inconsistent date formats, currency "
        "markers, duplicate line items, missing unit quantities), surveying enterprise BI dashboard interactions, and "
        "stress-testing web authentication flows. These findings translated directly into verifiable hardware, software, "
        "functional, and non-functional matrices documented in <b>TABLE II</b> through <b>TABLE V</b>.",
        styles["Body"],
    ))

    story.append(Paragraph("TABLE II. HARDWARE REQUIREMENTS (DEVELOPMENT &amp; END-USER ENVIRONMENTS)", styles["TableLabel"]))
    story.append(make_table(HARDWARE_REQ, [1.5 * inch, 2.45 * inch, 2.45 * inch], styles))
    story.append(Spacer(1, 6))

    story.append(Paragraph("TABLE III. SOFTWARE &amp; RUNTIME ENVIRONMENT STACK REQUIREMENTS", styles["TableLabel"]))
    story.append(make_table(SOFTWARE_REQ, [1.5 * inch, 3.55 * inch, 1.35 * inch], styles))
    story.append(Spacer(1, 6))

    story.append(Paragraph("TABLE IV. FUNCTIONAL REQUIREMENTS MATRIX (FR1 – FR15)", styles["TableLabel"]))
    story.append(make_table(FUNCTIONAL_REQ, [0.7 * inch, 5.7 * inch], styles))
    story.append(Spacer(1, 6))

    story.append(Paragraph("TABLE V. NON-FUNCTIONAL REQUIREMENTS SPECIFICATION (NFR1 – NFR6)", styles["TableLabel"]))
    story.append(make_table(NFR_REQ, [0.8 * inch, 1.4 * inch, 4.2 * inch], styles))
    story.append(Spacer(1, 8))

    story.append(Paragraph("2.3 Statement of Functionality", styles["SectionHeading"]))
    story.append(Paragraph("2.3.1 Data Ingestion, Hygiene &amp; Role Inference Engine", styles["SubHeading"]))
    story.append(Paragraph("2.3.1.1 Automated Spreadsheet Normalization &amp; Missing-Value Imputation", styles["SubHeading"]))
    story.append(Paragraph(
        "Raw commercial spreadsheets routinely fail strict relational parsers due to UTF-8 BOM encodings, whitespace-padded "
        "column names, currency characters ($, INR, EUR), thousand commas, mixed date notations, and empty cells. Upon "
        "file upload, the ingestion module validates extensions (.csv, .xls, .xlsx) and binary file limits (50 MB), reads "
        "tabular buffers via Pandas/OpenPyXL, standardizes column identifiers, eliminates exact duplicate rows, coerces "
        "numeric measures, imputes null numerical fields with median baselines, fills categorical nulls cleanly, and "
        "persists an auditable JSON quality report detailing completeness percentage and dropped records.",
        styles["Body"],
    ))
    story.append(Paragraph("2.3.1.2 Heuristic Role Detection &amp; Multi-Tenant Workspace Isolation", styles["SubHeading"]))
    story.append(Paragraph(
        "To eliminate brittle hardcoded column templates, InsightAI matches headers against keyword heuristics spanning "
        "revenue, profit, quantity, customer, product, category, region, order identifier, and timestamp roles while "
        "exposing interactive UI dropdown overrides whenever custom mappings are needed. Simultaneously, every dataset "
        "record and generated artifact carries an immutable foreign key referencing its owning user ID, validated on "
        "every API call via signed HS256 JWT bearer verification.",
        styles["Body"],
    ))

    story.append(Paragraph("2.3.2 Predictive ML Engine, Grounded Chat &amp; PDF Reporting", styles["SubHeading"]))
    story.append(Paragraph("2.3.2.1 Multi-Model Time-Series Sales Forecasting", styles["SubHeading"]))
    story.append(Paragraph(
        "The forecasting controller resamples cleaned transactional timestamps into contiguous daily revenue totals, engineers "
        "calendar covariates (day-of-week, cyclical Fourier sine/cosine features, lag-1/7/14 values, and rolling 7-day "
        "averages), and trains selectable regressors (XGBoost, Random Forest, Linear Regression, or Moving Average) "
        "across 7-, 30-, or 90-day horizons accompanied by 90% empirical prediction intervals and MAE/RMSE/MAPE benchmarks.",
        styles["Body"],
    ))
    story.append(Paragraph("2.3.2.2 Five-Tier K-Means RFM Segmentation &amp; Anomaly Surveillance", styles["SubHeading"]))
    story.append(Paragraph(
        "Customer engagement is modeled by aggregating Recency (days since final order), Frequency (order count), and "
        "Monetary total per customer ID, applying Z-score feature scaling via StandardScaler, and clustering accounts via "
        "K-Means into five ranked cohorts: VIP, Loyal, Potential, At-Risk, and Lost. In parallel, daily revenue vectors are "
        "screened by an Isolation Forest model (configurable 3%, 5%, or 10% contamination) reinforced by statistical Z-score "
        "and 1.5x IQR bounds to surface severe operational spikes or drops.",
        styles["Body"],
    ))
    story.append(Paragraph("2.3.2.3 Grounded Conversational Analytics &amp; Executive PDF Export", styles["SubHeading"]))
    story.append(Paragraph(
        "Rather than permitting unverified text completion, Ask InsightAI executes intent classification across revenue, "
        "margin, product, customer, region, forecast, and anomaly categories, reads computed Pandas summaries directly from "
        "the active dataset, returns cited natural-language explanations paired with structured chart arrays, and feeds "
        "verified metrics into ReportLab and Matplotlib to compile downloadable executive PDF briefings.",
        styles["Body"],
    ))

    story.append(Paragraph("2.4 Security, Access Control &amp; Cloud Readiness Constraints", styles["SectionHeading"]))
    story.append(Paragraph(
        "Security controls enforce salted bcrypt password hashing via Passlib, short-lived signed JWT tokens checked on every "
        "protected route via FastAPI Depends(get_current_user), strict CORS origin whitelisting matching production Vercel "
        "deployments, path-sanitized storage identifiers preventing directory traversal, and client-side cold-start health "
        "probes (/health) ensuring responsive Render container wakeups.",
        styles["Body"],
    ))

    story.append(Paragraph("2.5 Use-Case Diagram &amp; Behavioral Specifications", styles["SectionHeading"]))
    add_figure(
        story,
        ASSETS / "fig2_usecase.png",
        "Fig. 2. Use Case Diagram of InsightAI Multi-Tenant BI Platform",
        styles,
        width=6.45 * inch,
        height=3.35 * inch,
    )
    story.append(Paragraph(
        "<b>Fig. 2</b> illustrates actor boundaries across Authenticated Business Users, Demo Explorers, and Platform "
        "Administrators interacting with dataset ingestion, KPI exploration, ML forecasting/segmentation/anomaly modules, "
        "conversational Q&amp;A, and executive PDF exports. Formal triggers and expected postconditions for all core use "
        "cases are detailed in <b>TABLE VI</b>.",
        styles["Body"],
    ))
    story.append(Paragraph("TABLE VI. COMPREHENSIVE USE-CASE DESCRIPTIONS (UC-01 – UC-07)", styles["TableLabel"]))
    story.append(make_table(USE_CASES, [1.3 * inch, 1.3 * inch, 1.85 * inch, 1.95 * inch], styles))

    # ==================== CHAPTER 3 ====================
    story.append(PageBreak())
    story.append(Paragraph("Chapter 3: ANALYSIS, CONCEPTUAL DESIGN &amp; TECHNICAL ARCHITECTURE", styles["ChapterTitle"]))
    story.append(Paragraph(
        "Architectural analysis translates domain requirements into cohesive software abstractions, strict component "
        "interfaces, behavioral interaction flows, and normalized relational tables. InsightAI follows a decoupled "
        "four-tier architecture separating presentation state, HTTP/API routing, statistical computation, and persistence.",
        styles["Body"],
    ))

    story.append(Paragraph("3.1 Multi-Tier System &amp; Frontend Architecture", styles["SectionHeading"]))
    add_figure(
        story,
        ASSETS / "fig3_architecture.png",
        "Fig. 3. Four-Tier Technical Architecture of InsightAI",
        styles,
        width=6.45 * inch,
        height=3.40 * inch,
    )
    story.append(Paragraph(
        "As shown in <b>Fig. 3</b>, <b>Tier 1 (Presentation Layer)</b> renders a React 18 TypeScript Single-Page "
        "Application styled via Tailwind CSS utilities and interactive Recharts canvases. <b>Tier 2 (ASGI Gateway &amp; Auth "
        "Middleware)</b> executes FastAPI request routing, Pydantic v2 validation, CORS origin verification, rate limiting, "
        "and JWT identity extraction. <b>Tier 3 (Analytics &amp; ML Compute Layer)</b> encapsulates DataProcessor, "
        "AnalyticsEngine, ML modules (XGBoost, Scikit-learn), grounded LLM insight synthesis, and ReportLab PDF compilation. "
        "<b>Tier 4 (Persistence &amp; Storage)</b> stores normalized metadata in PostgreSQL/SQLite alongside immutable "
        "spreadsheet binaries on local disk or S3 buckets, supplemented by Celery and Redis for asynchronous execution.",
        styles["Body"],
    ))
    add_figure(
        story,
        ASSETS / "fig3b_frontend_arch.png",
        "Fig. 4. Frontend React Component, Context Provider &amp; API Client Architecture",
        styles,
        width=6.45 * inch,
        height=3.35 * inch,
    )
    story.append(Paragraph(
        "<b>Fig. 4</b> zooms into the browser presentation tier. Route components are wrapped with <b>React.lazy()</b> and "
        "<b>Suspense</b> inside BrowserRouter so landing-page visitors download minimal JavaScript bundles before signing in. "
        "Three centralized context providers—<b>AuthContext</b> (token lifecycle and profile state), <b>DatasetContext</b> "
        "(active workspace selection and seamless switching across datasets), and <b>ThemeContext</b> (obsidian-violet dark "
        "vs. daylight palette)—synchronize view updates cleanly, while the Axios client attaches Bearer tokens automatically "
        "and triggers non-blocking /health warmup pings.",
        styles["Body"],
    ))

    story.append(Paragraph("3.2 Dynamic Sequence Workflows", styles["SectionHeading"]))
    add_figure(
        story,
        ASSETS / "fig4_sequence.png",
        "Fig. 5. Sequence Diagram: Dataset Upload, Cleaning &amp; Predictive ML Pipeline",
        styles,
        width=6.45 * inch,
        height=3.35 * inch,
    )
    story.append(Paragraph(
        "<b>Fig. 5</b> traces end-to-end synchronous and analytical execution from multipart file submission to dashboard "
        "rendering. Upon POST /api/datasets/upload, FastAPI authenticates the Bearer token, forwards bytes to DataProcessor, "
        "saves cleaned parquet/CSV artifacts via StorageService, writes column statistics to DatasetColumn rows, and returns "
        "an immediate completeness score so the frontend immediately queries /overview, /forecast, /segmentation, and /anomalies.",
        styles["Body"],
    ))
    add_figure(
        story,
        ASSETS / "fig4b_sequence_chat_pdf.png",
        "Fig. 6. Sequence Diagram: Grounded Ask InsightAI &amp; Executive PDF Generation",
        styles,
        width=6.45 * inch,
        height=3.35 * inch,
    )
    story.append(Paragraph(
        "<b>Fig. 6</b> captures interactive decision workflows. During natural-language queries, Ask InsightAI computes fresh "
        "dataset-grounded figures via AnalyticsEngine before synthesizing prose and optional inline Recharts specs. Similarly, "
        "clicking Generate PDF triggers ReportService to render crisp Matplotlib charts in memory and embed them directly "
        "into a formatted multi-page ReportLab PDF stored in the reports directory for instant binary streaming.",
        styles["Body"],
    ))

    story.append(Paragraph("3.3 Object-Oriented Service &amp; Class Architecture", styles["SectionHeading"]))
    add_figure(
        story,
        ASSETS / "fig5_class.png",
        "Fig. 7. Class &amp; Service Module Diagram of InsightAI Backend",
        styles,
        width=6.45 * inch,
        height=3.35 * inch,
    )
    story.append(Paragraph(
        "<b>Fig. 7</b> presents the object-oriented and functional decomposition of core backend modules: "
        "<b>DataProcessor</b> handles extension validation, byte parsing, heuristic role assignment, and spreadsheet hygiene; "
        "<b>AnalyticsEngine</b> encapsulates stateful Pandas filtering across date, category, and region slices alongside KPI "
        "variance computation; <b>StorageService</b> provides uniform save/read abstractions over local disk and cloud object "
        "stores; ML modules (<b>forecast_sales</b>, <b>segment_customers</b>, <b>detect_anomalies</b>) isolate model fitting "
        "and interval estimation; <b>LLMInsightsService</b> enforces strictly grounded reasoning; and <b>ReportService</b> "
        "orchestrates executive document synthesis.",
        styles["Body"],
    ))

    story.append(Paragraph("3.4 Data Flow Modeling (Level 0 &amp; Level 1 DFDs)", styles["SectionHeading"]))
    add_figure(
        story,
        ASSETS / "fig6a_dfd_level0.png",
        "Fig. 8. Context-Level Data Flow Diagram (Level 0 DFD) of InsightAI",
        styles,
        width=5.9 * inch,
        height=2.75 * inch,
    )
    add_figure(
        story,
        ASSETS / "fig6_dfd.png",
        "Fig. 9. Detailed Data Flow Diagram (Level 1 DFD) of InsightAI",
        styles,
        width=6.45 * inch,
        height=3.30 * inch,
    )
    story.append(Paragraph(
        "At the highest abstraction shown in <b>Fig. 8 (Level 0 Context DFD)</b>, the Business User submits spreadsheets, "
        "filter criteria, and questions to InsightAI (Process 0.0) and receives KPIs, forecasts, cohorts, alerts, and PDF "
        "documents backed by PostgreSQL and File Storage. Expanding this core in <b>Fig. 9 (Level 1 DFD)</b> decomposes data "
        "movement into Process 1.0 (Authentication &amp; Upload Validation), Process 2.0 (Cleaning &amp; Role Inference), Process "
        "3.0 (AnalyticsEngine &amp; ML Models), and Process 4.0 (Grounded Q&amp;A &amp; PDF Report Synthesis), eliminating "
        "ambiguous state mutations across storage stores D1 and D2.",
        styles["Body"],
    ))

    story.append(Paragraph("3.5 Responsive User Interface &amp; Visual Design System", styles["SectionHeading"]))
    story.append(Paragraph(
        "InsightAI's visual language adopts an obsidian-violet and royal-purple executive dark theme (#090616 base canvas, "
        "#130D2B elevated glass cards, #7C3AED primary accents) paired with a high-contrast light-mode alternative toggled "
        "globally. Every dashboard screen enforces consistent KPI card hierarchies (numeric hero value + trend delta pill), "
        "hover tooltips on Recharts canvases, collapsible mobile sidebar navigation, persistent dataset selector pills, and "
        "semantic alert colors (violet/indigo for core trends, emerald for growth/Potential tier, amber for warnings/At-Risk, "
        "and crimson for critical Lost cohorts or negative anomalies).",
        styles["Body"],
    ))

    story.append(Paragraph("3.6 Relational Database Schema &amp; E-R Modeling", styles["SectionHeading"]))
    add_figure(
        story,
        ASSETS / "fig7_er.png",
        "Fig. 10. Entity-Relationship (E-R) Diagram of InsightAI PostgreSQL Schema",
        styles,
        width=6.45 * inch,
        height=3.35 * inch,
    )
    story.append(Paragraph(
        "<b>Fig. 10</b> illustrates the third-normal-form relational database design implemented via SQLAlchemy 2.0 models. "
        "One <b>User</b> owns many <b>Dataset</b> and <b>Report</b> records via cascading foreign keys; each <b>Dataset</b> "
        "tracks both immutable raw file paths and cleaned CSV paths alongside JSON data-quality audits, fanning out in 1:N "
        "cardinality to <b>DatasetColumn</b> metadata definitions and cached <b>AnalyticsResult</b> JSON snapshots. Detailed "
        "columns and integrity constraints appear in <b>TABLE VII</b>.",
        styles["Body"],
    ))
    story.append(Paragraph("TABLE VII. NORMALIZED POSTGRESQL DATABASE SCHEMA SPECIFICATION (5 TABLES)", styles["TableLabel"]))
    for tbl_name, rows in SCHEMA_TABLES:
        story.append(Paragraph(f"Entity Table: <b>{tbl_name}</b>", styles["SubHeading"]))
        story.append(make_table(rows, [1.25 * inch, 1.15 * inch, 1.75 * inch, 2.25 * inch], styles))
        story.append(Spacer(1, 5))
    story.append(Spacer(1, 8))

    story.append(Paragraph("3.7 RESTful API Endpoint Contract Specification", styles["SectionHeading"]))
    story.append(Paragraph(
        "Client-server communication follows strict REST conventions with OpenAPI 3.1 validation schemas across authentication, "
        "dataset lifecycle management, multi-dimensional KPI queries, predictive ML inference, conversational Q&amp;A, and "
        "binary PDF streaming. All 22 production routes are cataloged in <b>TABLE VIII</b>.",
        styles["Body"],
    ))
    story.append(Paragraph("TABLE VIII. CORE RESTFUL API ENDPOINT CONTRACT SPECIFICATION (22 ROUTES)", styles["TableLabel"]))
    story.append(make_table(API_ENDPOINTS, [2.2 * inch, 0.7 * inch, 3.5 * inch], styles))
