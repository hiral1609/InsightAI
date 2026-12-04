from pathlib import Path
from reportlab.lib.units import inch
from reportlab.platypus import Image, KeepTogether, PageBreak, Paragraph, Spacer

from report_data import (
    API_ENDPOINTS,
    COMPARISON_TABLE,
    DATASET_TABLE,
    FUNCTIONAL_REQ,
    NFR_REQ,
    RISK_MITIGATION_TABLE,
    SCHEMA_TABLES,
    TECH_JUSTIFICATION,
    USE_CASES,
)

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "report_assets"


def _fig(story, path: Path, caption: str, styles, w=5.77 * inch, h=4.45 * inch):
    if not path.exists():
        raise FileNotFoundError(f"Missing diagram asset: {path}")
    img = Image(str(path), width=w, height=h, kind="proportional")
    img.hAlign = "CENTER"
    story.append(
        KeepTogether(
            [
                Spacer(1, 0.08 * inch),
                img,
                Spacer(1, 0.06 * inch),
                Paragraph(caption, styles["Caption"]),
                Spacer(1, 0.12 * inch),
            ]
        )
    )


def _tbl(story, label: str, rows, widths, styles, make_table, pad_y=5.0):
    story.append(Spacer(1, 0.06 * inch))
    story.append(Paragraph(label, styles["TableLabel"]))
    story.append(make_table(rows, widths, styles, pad_y=pad_y))
    story.append(Spacer(1, 0.12 * inch))


def append_ch1_4(story, styles, make_table, next_template):
    story.append(next_template("Body"))
    story.append(PageBreak())

    # ==================== CHAPTER 1 ====================
    story.append(Paragraph("CHAPTER 1 — INTRODUCTION &amp; BACKGROUND", styles["ChapterTitle"]))

    story.append(Paragraph("1.1 Background and Motivation", styles["SectionHeading"]))
    story.append(Paragraph(
        "Modern small and medium enterprises (SMEs), retail operators, and SaaS teams generate continuous streams of "
        "transactional, inventory, and customer interaction records across point-of-sale tools, ERP exports, and "
        "spreadsheet workbooks. While raw operational data is abundant, converting heterogeneous CSV and Excel files into "
        "reliable executive insights typically demands dedicated data engineering pipelines, manual SQL modeling, and "
        "specialized machine learning expertise that non-technical managers rarely possess.",
        styles["Body"],
    ))
    story.append(Paragraph(
        "Existing analytics solutions sit at two inconvenient extremes. On one end, desktop spreadsheets offer rapid "
        "ad-hoc filtering but break down on malformed timestamps, duplicate orders, mixed currency formatting, and "
        "multi-thousand-row predictive modeling. On the other end, enterprise business intelligence suites require steep "
        "per-seat licensing, static schema configuration before any chart can render, and disconnected data science "
        "notebooks for forecasting, customer segmentation, and anomaly detection.",
        styles["Body"],
    ))
    story.append(Paragraph(
        "InsightAI addresses this operational gap by unifying automated tabular data hygiene, heuristic schema-role "
        "inference, executive KPI visualization, classical and gradient-boosted machine learning models, retrieval-grounded "
        "conversational Q&amp;A, and downloadable PDF reporting inside a cohesive full-stack web application.",
        styles["Body"],
    ))

    story.append(Paragraph("1.2 Problem Statement", styles["SectionHeading"]))
    story.append(Paragraph(
        "Decision-makers uploading real-world business exports routinely encounter inconsistent date strings, missing metric "
        "cells, duplicate transaction identifiers, currency symbols embedded inside numeric fields, and arbitrary column "
        "names such as order_dt, amt_usd, or cust_id. Traditional dashboards either fail during ingestion or display "
        "skewed totals computed directly from corrupted rows. Furthermore, integrating generative AI assistants directly "
        "over tabular datasets introduces severe hallucination risk when language models fabricate revenue numbers rather "
        "than citing deterministic calculations.",
        styles["Body"],
    ))
    story.append(Paragraph(
        "Therefore, there is a clear engineering need for a unified, cloud-deployable business intelligence platform capable "
        "of cleaning arbitrary tabular uploads automatically, mapping semantic roles transparently, running multi-track "
        "predictive analytics with measurable evaluation baselines, and enforcing deterministic numerical grounding on all "
        "natural-language insights and automated executive PDF reports.",
        styles["Body"],
    ))

    story.append(Paragraph("1.3 Objectives of the Project", styles["SectionHeading"]))
    for obj in [
        "<b>Automated Data Hygiene &amp; Quality Scoring:</b> Design an ingestion service that parses CSV and Excel uploads, strips currency/formatting noise, removes exact duplicates, imputes missing values deterministically, and produces a quantified dataset quality score.",
        "<b>Semantic Column-Role Inference:</b> Implement heuristic matching across nine core business roles (date, revenue, profit, cost, quantity, category, product, customer, region) with interactive user overrides.",
        "<b>Interactive Multi-Page KPI Dashboards:</b> Deliver responsive visual analytics with cross-filtering by date range, category, and region alongside clean executive KPIs.",
        "<b>Predictive Machine Learning Suite:</b> Integrate time-series sales forecasting (Linear Regression, Random Forest, XGBoost with 90% intervals), K-Means RFM customer segmentation, and hybrid Isolation Forest / Z-score anomaly detection.",
        "<b>Grounded Ask InsightAI &amp; Automated PDF Reporting:</b> Combine exact Pandas ground-truth aggregations with OpenAI/Gemini synthesis (with offline fallback) and one-click ReportLab executive PDF exports.",
    ]:
        story.append(Paragraph(f"• {obj}", styles["Bullet"]))

    story.append(Paragraph("1.4 Scope of the Project", styles["SectionHeading"]))
    story.append(Paragraph(
        "The scope of InsightAI covers authenticated multi-tenant workspaces, a zero-login 1-click guest demonstration mode "
        "preloaded with the Superstore 1,503-row benchmark dataset, CSV/XLSX dataset management, heuristic role overrides, "
        "dynamic KPI filtering, predictive machine learning inference, natural-language chat with inline Recharts visualizations, "
        "and containerized web deployment via React + Vite (Vercel) and FastAPI + SQLAlchemy (Render / Docker).",
        styles["Body"],
    ))

    story.append(Paragraph("1.5 Literature Survey and Existing System Comparison", styles["SectionHeading"]))
    story.append(Paragraph(
        "A comparative evaluation of spreadsheet workflows, legacy enterprise BI platforms (Power BI / Tableau), and InsightAI "
        "was conducted across schema flexibility, automated cleaning, built-in machine learning, AI grounding, and deployment "
        "portability. As summarized in TABLE I, existing tools either omit automated preprocessing or delegate predictive "
        "pipelines and conversational explanations to paid add-on ecosystems.",
        styles["Body"],
    ))
    _tbl(
        story,
        "TABLE I. LITERATURE SURVEY &amp; PLATFORM COMPARISON",
        COMPARISON_TABLE,
        [1.25 * inch, 1.45 * inch, 1.50 * inch, 1.55 * inch],
        styles,
        make_table,
    )

    # ==================== CHAPTER 2 ====================
    story.append(PageBreak())
    story.append(Paragraph("CHAPTER 2 — REQUIREMENTS &amp; PLANNING", styles["ChapterTitle"]))

    story.append(Paragraph("2.1 Functional Requirements Specification", styles["SectionHeading"]))
    story.append(Paragraph(
        "Fifteen functional requirements (FR1 through FR15) were formalized during initial architecture design to span "
        "identity access control, deterministic ingestion, interactive analytics, predictive modeling, grounded natural-language "
        "chat, and automated report generation, as listed in TABLE II.",
        styles["Body"],
    ))
    _tbl(
        story,
        "TABLE II. FUNCTIONAL REQUIREMENTS MATRIX (FR1–FR15)",
        FUNCTIONAL_REQ,
        [0.65 * inch, 5.10 * inch],
        styles,
        make_table,
    )

    story.append(Paragraph("2.2 Non-Functional Requirements Specification", styles["SectionHeading"]))
    story.append(Paragraph(
        "Non-functional requirements (NFR1 through NFR6) establish latency SLAs, tenant isolation, cryptographic password "
        "hashing, strict LLM numerical grounding, and storage abstraction portability across local volumes and AWS S3.",
        styles["Body"],
    ))
    _tbl(
        story,
        "TABLE III. NON-FUNCTIONAL REQUIREMENTS SPECIFICATION (NFR1–NFR6)",
        NFR_REQ,
        [0.65 * inch, 3.85 * inch, 1.25 * inch],
        styles,
        make_table,
    )

    story.append(Paragraph("2.3 System Feasibility Study &amp; Stack Justification", styles["SectionHeading"]))
    story.append(Paragraph(
        "<b>Technical Feasibility:</b> Python 3.11 with FastAPI provides native async HTTP dispatch paired directly with "
        "high-performance C-backed analytics libraries (Pandas, NumPy, scikit-learn, XGBoost), eliminating cross-language IPC "
        "overhead between the API gateway and machine learning pipeline.",
        styles["Body"],
    ))
    story.append(Paragraph(
        "<b>Operational &amp; Economic Feasibility:</b> Built entirely atop open-source frameworks (React 18, FastAPI, PostgreSQL, "
        "SQLite dev fallback, ReportLab), the platform eliminates proprietary BI licensing fees while deploying seamlessly on "
        "managed free/low-cost cloud tiers (Vercel + Render + Supabase).",
        styles["Body"],
    ))
    _tbl(
        story,
        "TABLE IV. TECHNOLOGY STACK SELECTION JUSTIFICATION",
        TECH_JUSTIFICATION,
        [1.25 * inch, 1.45 * inch, 3.05 * inch],
        styles,
        make_table,
    )

    story.append(Paragraph("2.4 Project Planning and Iterative Timeline", styles["SectionHeading"]))
    story.append(Paragraph(
        "Engineering execution followed a four-month iterative milestone plan spanning requirement discovery, schema design, "
        "data cleaning engine construction, predictive ML modeling, grounded LLM chat synthesis, end-to-end automated testing, "
        "and cloud deployment verification. Fig. 1 presents the project Gantt chart across Weeks 1–16.",
        styles["Body"],
    ))
    _fig(
        story,
        ASSETS / "fig_gantt.png",
        "Fig. 1. Project Planning &amp; Iterative Delivery Gantt Chart (InsightAI).",
        styles,
    )

    story.append(Paragraph("2.5 Risk Analysis and Mitigation Plan", styles["SectionHeading"]))
    story.append(Paragraph(
        "Proactive technical risk modeling identified five critical failure vectors—AI hallucination, schema ambiguity, cold-start "
        "cloud latency, unauthorized dataset traversal, and unparseable spreadsheet inputs—and mapped each to concrete "
        "architectural controls summarized in TABLE V.",
        styles["Body"],
    ))
    _tbl(
        story,
        "TABLE V. RISK ANALYSIS &amp; MITIGATION PLAN",
        RISK_MITIGATION_TABLE,
        [1.05 * inch, 1.45 * inch, 1.00 * inch, 2.25 * inch],
        styles,
        make_table,
    )

    story.append(Paragraph("2.6 Actor Identification and Use Case Modeling", styles["SectionHeading"]))
    story.append(Paragraph(
        "Four primary actors interact within the InsightAI boundary: the Registered Business User, the Demo Explorer, the "
        "Platform Administrator, and external LLM / Object Storage integrations. Fig. 2 illustrates the standard UML Use Case "
        "diagram with &lt;&lt;include&gt;&gt; and &lt;&lt;extend&gt;&gt; dependencies, and TABLE VI details the preconditions and "
        "postconditions of UC-01 through UC-08.",
        styles["Body"],
    ))
    _fig(
        story,
        ASSETS / "fig2_usecase.png",
        "Fig. 2. UML Use Case Diagram of InsightAI Platform.",
        styles,
    )
    _tbl(
        story,
        "TABLE VI. COMPREHENSIVE USE-CASE DESCRIPTIONS (UC-01–UC-08)",
        USE_CASES,
        [0.90 * inch, 1.50 * inch, 0.85 * inch, 1.25 * inch, 1.25 * inch],
        styles,
        make_table,
    )

    # ==================== CHAPTER 3 ====================
    story.append(PageBreak())
    story.append(Paragraph("CHAPTER 3 — SYSTEM DESIGN &amp; ARCHITECTURE", styles["ChapterTitle"]))

    story.append(Paragraph("3.1 High-Level Four-Tier Technical Architecture", styles["SectionHeading"]))
    story.append(Paragraph(
        "InsightAI implements a cleanly decoupled four-tier architecture separating browser presentation, REST gateway security, "
        "domain analytics/ML engines, and hybrid relational/object persistence. Fig. 3 depicts the communication pathways "
        "across all four tiers.",
        styles["Body"],
    ))
    _fig(
        story,
        ASSETS / "fig3_architecture.png",
        "Fig. 3. Four-Tier Technical Architecture Diagram of InsightAI.",
        styles,
    )

    story.append(Paragraph("3.2 End-to-End Request Sequence Modeling", styles["SectionHeading"]))
    story.append(Paragraph(
        "When a user uploads a spreadsheet or triggers machine learning analysis, requests propagate sequentially from the React "
        "client through JWT verification, deterministic Pandas data sanitization, PostgreSQL column persistence, and scikit-learn / "
        "XGBoost inference. Fig. 4 illustrates the synchronous and asynchronous message exchanges across lifelines.",
        styles["Body"],
    ))
    _fig(
        story,
        ASSETS / "fig4_sequence.png",
        "Fig. 4. UML Sequence Diagram: Dataset Upload, Cleaning &amp; ML Pipeline.",
        styles,
    )

    story.append(Paragraph("3.3 Data Flow Architecture (Level 0 &amp; Level 1 DFD)", styles["SectionHeading"]))
    story.append(Paragraph(
        "Using standard Yourdon-DeMarco notation, the Context-Level Data Flow Diagram (Level 0 DFD, Fig. 5) establishes the external "
        "system boundary of InsightAI between Business Users, the PostgreSQL &amp; File Store (D1), and optional External LLM APIs. "
        "Decomposing Process 0.0 yields the Detailed Level 1 DFD (Fig. 6), tracing Auth &amp; Upload (1.0), Clean &amp; Map Roles (2.0), "
        "KPIs &amp; ML Inference (3.0), and Ask AI &amp; PDF Report (4.0) across persistent data stores D1–D3.",
        styles["Body"],
    ))
    _fig(
        story,
        ASSETS / "fig6a_dfd_level0.png",
        "Fig. 5. Context-Level Data Flow Diagram (Level 0 DFD) of InsightAI.",
        styles,
    )
    story.append(Paragraph(
        "Decomposing Context Process 0.0 exposes four internal sub-processes: Auth &amp; Upload (1.0), Clean &amp; Map Roles (2.0), "
        "KPIs &amp; ML Inference (3.0), and Ask AI &amp; PDF Report (4.0), persisting structured records across Users &amp; Datasets DB (D1), "
        "Raw &amp; Clean File Store (D2), and ML Results &amp; PDFs (D3), as depicted in the Level 1 DFD (Fig. 6).",
        styles["Body"],
    ))
    _fig(
        story,
        ASSETS / "fig6_dfd.png",
        "Fig. 6. Detailed Data Flow Diagram (Level 1 DFD) of InsightAI.",
        styles,
    )

    story.append(Paragraph("3.4 Conceptual Entity-Relationship &amp; Relational Schema Design", styles["SectionHeading"]))
    story.append(Paragraph(
        "Relational state is normalized across five SQLAlchemy ORM entities: User, Dataset, DatasetColumn, AnalyticsResult, "
        "and Report. Fig. 7 presents the Chen Entity-Relationship (E-R) diagram depicting entity rectangles, primary-key and "
        "attribute ovals, relationship diamonds (Uploads, Defines, Generates, Summarizes, Exports), and cardinalities, while "
        "TABLE VII specifies all SQL column types and constraints.",
        styles["Body"],
    ))
    _fig(
        story,
        ASSETS / "fig7_er.png",
        "Fig. 7. Chen Entity-Relationship (E-R) Diagram of InsightAI Database Schema.",
        styles,
    )
    story.append(Paragraph("TABLE VII. NORMALIZED POSTGRESQL DATABASE SCHEMA SPECIFICATION", styles["TableLabel"]))
    for tbl_name, rows in SCHEMA_TABLES:
        story.append(Paragraph(f"Entity Table: {tbl_name}", styles["SubHeading"]))
        story.append(make_table(rows, [1.15 * inch, 1.15 * inch, 1.20 * inch, 2.25 * inch], styles, pad_y=4.5))
        story.append(Spacer(1, 0.08 * inch))

    story.append(Paragraph("3.5 Object-Oriented Backend Class &amp; REST API Contracts", styles["SectionHeading"]))
    story.append(Paragraph(
        "Backend services follow strict single-responsibility boundaries among Dataset, DataProcessor, StorageService, "
        "AnalyticsEngine, MLPredictorSuite, and LLMAndReportService, as illustrated in the UML Class diagram (Fig. 8). "
        "All twenty-two authenticated HTTP endpoints exposed by FastAPI are documented in TABLE VIII.",
        styles["Body"],
    ))
    _fig(
        story,
        ASSETS / "fig5_class.png",
        "Fig. 8. UML Class &amp; Service Module Diagram of InsightAI Backend.",
        styles,
    )
    _tbl(
        story,
        "TABLE VIII. CORE RESTFUL API ENDPOINT CONTRACT SPECIFICATION",
        API_ENDPOINTS,
        [1.95 * inch, 0.70 * inch, 3.10 * inch],
        styles,
        make_table,
        pad_y=4.2,
    )

    story.append(KeepTogether([
        Paragraph("3.6 Cloud Deployment &amp; Container Orchestration Design", styles["SectionHeading"]),
        Paragraph(
            "Production hosting pairs a Vercel global edge CDN serving static Vite + React bundles with a containerized FastAPI "
            "runtime backed by Render Managed PostgreSQL and AWS S3 (or local filesystem volumes in Docker Compose setups). "
            "Automated GitHub Actions verify Vitest and Pytest prior to rollout, as shown in Fig. 9.",
            styles["Body"],
        ),
        Spacer(1, 0.06 * inch),
        Image(str(ASSETS / "fig_ci_deploy.png"), width=5.77 * inch, height=4.35 * inch, kind="proportional"),
        Spacer(1, 0.06 * inch),
        Paragraph("Fig. 9. DevOps CI/CD &amp; Production Cloud / Local Deployment Architecture.", styles["Caption"]),
    ]))

    # ==================== CHAPTER 4 ====================
    story.append(PageBreak())
    story.append(Paragraph("CHAPTER 4 — METHODOLOGY / MODEL DEVELOPMENT", styles["ChapterTitle"]))

    story.append(Paragraph("4.1 Multi-Track Machine Learning Pipeline Architecture", styles["SectionHeading"]))
    story.append(Paragraph(
        "Following dataset ingestion and role verification, cleaned Pandas DataFrames enter a deterministic feature engineering "
        "stage that branches into three independent analytical tracks: (A) Daily Time-Series Forecasting, (B) RFM Customer "
        "Value Clustering, and (C) Hybrid Revenue Anomaly Detection. Fig. 10 illustrates this multi-track pipeline.",
        styles["Body"],
    ))
    _fig(
        story,
        ASSETS / "fig_ml_pipeline.png",
        "Fig. 10. Machine Learning Feature Engineering &amp; Multi-Track Inference Pipeline.",
        styles,
    )

    story.append(Paragraph("4.2 Benchmark Datasets &amp; Automated Schema Mapping", styles["SectionHeading"]))
    story.append(Paragraph(
        "Three curated repository datasets—covering clean executive retail orders, intentionally degraded e-commerce exports, "
        "and SaaS subscription MRR logs—were standardized to evaluate ingestion accuracy and predictive generalization. "
        "During ingestion, DataProcessor scores column headers against domain keyword dictionaries (supporting nine semantic "
        "roles) alongside type coercion verification. TABLE IX documents each benchmark file.",
        styles["Body"],
    ))
    _tbl(
        story,
        "TABLE IX. BENCHMARK DATASET DESCRIPTIONS &amp; QUALITY PROFILES",
        DATASET_TABLE,
        [1.25 * inch, 1.00 * inch, 1.25 * inch, 2.25 * inch],
        styles,
        make_table,
    )

    story.append(Paragraph("4.3 Data Preprocessing, Imputation &amp; Outlier Hygiene", styles["SectionHeading"]))
    story.append(Paragraph(
        "Incoming tables undergo a five-step deterministic cleaning sequence: (1) empty row and empty header pruning; "
        "(2) currency symbol stripping ('$', '€', 'INR', commas) followed by numeric parsing; (3) multi-format timestamp "
        "parsing supporting ISO-8601, US, and European date strings; (4) exact duplicate removal; and (5) missing value "
        "imputation (median fill for numeric metrics, forward-fill/drop for missing dates, and 'Unknown' placeholder assignment "
        "for missing categorical dimensions). On sales_messy.csv (225 raw rows), this pipeline cleanly removes 5 duplicate/invalid "
        "records and raises data completeness to 99.11% in 11.7 ms.",
        styles["Body"],
    ))

    story.append(Paragraph("4.4 Forecasting, RFM Clustering &amp; Anomaly Detection Algorithms", styles["SectionHeading"]))
    story.append(Paragraph(
        "<b>Time-Series Forecasting (Track A):</b> Daily aggregated revenue sequences generate lag features (1, 7, 14, 30 days), "
        "rolling 7-day / 14-day means, and calendar features (day-of-week, month, trend index). Three candidate algorithms—Linear "
        "Regression (OLS baseline), Random Forest Regressor (100 trees, max depth 10), and XGBoost Regressor (100 estimators, "
        "learning rate 0.08)—compete via chronological 80/20 holdout evaluation with 90% prediction intervals (+/- 1.645 x residual RMSE).",
        styles["Body"],
    ))
    story.append(Paragraph(
        "<b>Customer RFM Segmentation (Track B):</b> Customer transactions are aggregated into Recency (days since latest order), "
        "Frequency (distinct orders), and Monetary (total net revenue), standardized using StandardScaler (zero mean, unit variance), "
        "and partitioned via K-Means (k = min(5, unique buyers), n_init = 10). Centroids are automatically sorted and labeled "
        "into business tiers: VIP Champions, Loyal High-Value, Potential Loyalists, Regular Customers, and At-Risk.",
        styles["Body"],
    ))
    story.append(Paragraph(
        "<b>Hybrid Anomaly Detection (Track C):</b> Daily revenue residuals are evaluated concurrently by scikit-learn Isolation "
        "Forest (contamination = 0.06, random_state = 42) and rolling statistical Z-score thresholding (|z| &gt;= 2.0), flagging high-confidence "
        "revenue spikes or drops together with severity scores and plain-English driver descriptions.",
        styles["Body"],
    ))

    story.append(Paragraph("4.5 Model Training Protocol &amp; Grounded LLM Synthesis", styles["SectionHeading"]))
    story.append(Paragraph(
        "Because tabular schemas vary dynamically per upload, all ML estimators fit deterministically at runtime on the user's "
        "cleaned dataset slice without pre-baked weight assumptions. For conversational Q&amp;A, LLMAndReportService computes exact "
        "Pandas summary statistics (total revenue, profit margin, best category, regional shares, anomaly dates, and forecast "
        "projections) first, injects the structured JSON ground truth into the system prompt alongside schema safeguards, and "
        "streams verified answers—falling back seamlessly to rule-based deterministic synthesis whenever external API keys are absent.",
        styles["Body"],
    ))
