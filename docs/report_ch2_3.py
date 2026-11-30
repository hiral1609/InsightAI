from pathlib import Path
from reportlab.lib.units import inch
from reportlab.platypus import Image, PageBreak, Paragraph, Spacer
from report_data import (
    API_ENDPOINTS, FUNCTIONAL_REQ, HARDWARE_REQ, NFR_REQ, SCHEMA_TABLES, SOFTWARE_REQ, USE_CASES,
)

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "report_assets"


def add_figure(story, img_path: Path, caption: str, styles, width=6.2 * inch, height=3.45 * inch):
    if img_path.exists():
        img = Image(str(img_path), width=width, height=height, kind="proportional")
        img.hAlign = "CENTER"
        story.append(Spacer(1, 8))
        story.append(img)
        story.append(Paragraph(caption, styles["Caption"]))


def append_ch2_3(story, styles, make_table):
    # ==================== CHAPTER 2 ====================
    story.append(PageBreak())
    story.append(Paragraph("Chapter 2: REQUIREMENT ENGINEERING", styles["ChapterTitle"]))
    story.append(Paragraph(
        "Requirement engineering establishes the technical boundaries, feasibility, and verifiable behavioral specifications "
        "that guide system architecture, database modeling, and testing.",
        styles["Body"],
    ))
    story.append(Paragraph("2.1 Feasibility Study (Technical, Economical, Operational)", styles["SectionHeading"]))
    story.append(Paragraph("Technical Feasibility", styles["SubHeading"]))
    story.append(Paragraph(
        "InsightAI relies on battle-tested, open-source Python and JavaScript libraries. FastAPI provides asynchronous REST "
        "handling and Pydantic v2 validation; Pandas and NumPy handle tabular cleaning efficiently in memory; Scikit-learn "
        "and XGBoost execute forecasting, clustering, and anomaly detection rapidly on standard CPUs without requiring dedicated GPUs; "
        "and React + Vite + Tailwind CSS deliver responsive client-side rendering.",
        styles["Body"],
    ))
    story.append(Paragraph("Economical Feasibility", styles["SubHeading"]))
    story.append(Paragraph(
        "All core frameworks (Python, FastAPI, PostgreSQL, Redis, Celery, React, Recharts, Docker) are open-source with zero "
        "licensing fees. Furthermore, InsightAI's built-in rule-based insights engine allows full operation even when no paid "
        "LLM API key is configured, and the production stack deploys cleanly on Render and Vercel free tiers.",
        styles["Body"],
    ))
    story.append(Paragraph("Operational Feasibility", styles["SubHeading"]))
    story.append(Paragraph(
        "The inclusion of a 1-Click Demo Workspace, drag-and-drop file upload, automatic role mapping with manual override "
        "controls, and mobile-responsive navigation ensures that both technical and non-technical users can adopt the platform immediately.",
        styles["Body"],
    ))

    story.append(Paragraph("2.2 Requirement Collection &amp; Analysis", styles["SectionHeading"]))
    story.append(Paragraph(
        "Requirements were synthesized by analyzing standard retail/SaaS sales export schemas and core executive BI workflows: "
        "ingestion tolerance for noisy spreadsheets, period-over-period KPI tracking, multi-horizon forecasting, customer "
        "retention segmentation, anomaly alerting, and automated PDF reporting.",
        styles["Body"],
    ))

    story.append(PageBreak())
    story.append(Paragraph("2.3 Hardware &amp; Software Requirements", styles["SectionHeading"]))
    story.append(Paragraph("TABLE II HARDWARE REQUIREMENTS", styles["TableLabel"]))
    story.append(make_table(HARDWARE_REQ, [1.3 * inch, 2.6 * inch, 2.6 * inch], styles))
    story.append(Spacer(1, 10))
    story.append(Paragraph("TABLE III SOFTWARE REQUIREMENTS &amp; TECHNOLOGY STACK", styles["TableLabel"]))
    story.append(make_table(SOFTWARE_REQ, [1.5 * inch, 3.6 * inch, 1.4 * inch], styles))

    story.append(PageBreak())
    story.append(Paragraph("2.4 Functional &amp; Non-Functional Requirements", styles["SectionHeading"]))
    story.append(Paragraph("TABLE IV FUNCTIONAL REQUIREMENTS (FR1 – FR15)", styles["TableLabel"]))
    story.append(make_table(FUNCTIONAL_REQ, [0.8 * inch, 5.7 * inch], styles))
    story.append(Spacer(1, 10))
    story.append(Paragraph("TABLE V NON-FUNCTIONAL REQUIREMENTS (NFR1 – NFR6)", styles["TableLabel"]))
    story.append(make_table(NFR_REQ, [0.8 * inch, 4.5 * inch, 1.2 * inch], styles))

    story.append(PageBreak())
    story.append(Paragraph("2.5 Use-Case Diagram &amp; Descriptions", styles["SectionHeading"]))
    story.append(Paragraph(
        "Figure 2 illustrates the interactions between Business Users, Admin Users, and backend ML/Storage services across "
        "authentication, dataset management, analytics, ML inference, conversational querying, and PDF reporting.",
        styles["Body"],
    ))
    add_figure(story, ASSETS / "fig2_usecase.png", "Fig. 2. Use Case Diagram of InsightAI", styles)
    story.append(Paragraph("TABLE VI USE-CASE DESCRIPTIONS", styles["TableLabel"]))
    story.append(make_table(USE_CASES, [1.1 * inch, 2.1 * inch, 0.8 * inch, 1.2 * inch, 1.3 * inch], styles))

    # ==================== CHAPTER 3 ====================
    story.append(PageBreak())
    story.append(Paragraph("Chapter 3: ANALYSIS, CONCEPTUAL DESIGN &amp; TECHNICAL ARCHITECTURE", styles["ChapterTitle"]))
    story.append(Paragraph("3.1 Technical Architecture", styles["SectionHeading"]))
    story.append(Paragraph(
        "InsightAI uses a clean, decoupled four-tier architecture designed for maintainability, horizontal scalability, and security:",
        styles["Body"],
    ))
    for layer in [
        "<b>Presentation Layer (Frontend SPA):</b> Built with React 18, TypeScript, Vite 6, Tailwind CSS, and Recharts. Uses lazy route-level code splitting, Axios JWT interceptors, Theme/Toast/Auth/Dataset contexts, and responsive layouts.",
        "<b>API &amp; Security Layer (FastAPI):</b> Exposes REST endpoints validated via Pydantic v2 schemas, guarded by OAuth2 Bearer JWT dependencies, CORS rules, and sliding-window per-IP rate limiting.",
        "<b>Processing, Analytics &amp; ML Layer:</b> Modular Python packages for spreadsheet ingestion/cleaning, reusable Pandas KPI computation, XGBoost/RF/Linear/MA forecasting, RFM K-Means clustering, Isolation Forest anomaly detection, grounded LLM/rule insights, and ReportLab PDF generation.",
        "<b>Persistence &amp; Async Worker Layer:</b> PostgreSQL (via SQLAlchemy 2.0 &amp; Alembic) stores relational metadata and cached JSON results; Celery + Redis handle asynchronous background processing; and StorageService abstracts local disk and AWS S3.",
    ]:
        story.append(Paragraph(f"• {layer}", styles["Bullet"]))
    add_figure(story, ASSETS / "fig3_architecture.png", "Fig. 3. Multi-Tier Technical Architecture of InsightAI", styles)

    story.append(PageBreak())
    story.append(Paragraph("3.2 Sequence Diagram", styles["SectionHeading"]))
    story.append(Paragraph(
        "Figure 4 traces the end-to-end execution sequence from file upload through validation, data cleaning, schema "
        "persistence, ML pipeline execution, and interactive dashboard rendering.",
        styles["Body"],
    ))
    add_figure(story, ASSETS / "fig4_sequence.png", "Fig. 4. Sequence Diagram: Dataset Upload, Cleaning, ML Analysis &amp; Dashboard", styles)

    story.append(Paragraph("3.3 Class &amp; Service Module Diagram", styles["SectionHeading"]))
    story.append(Paragraph(
        "Figure 5 highlights the core service classes and functional modules inside the InsightAI backend, showing clear "
        "separation of concerns across ingestion, analytics, storage, ML, AI insights, and PDF report synthesis.",
        styles["Body"],
    ))
    add_figure(story, ASSETS / "fig5_class.png", "Fig. 5. Class &amp; Service Module Diagram of InsightAI", styles)

    story.append(PageBreak())
    story.append(Paragraph("3.4 Data Flow Diagram (Level 1)", styles["SectionHeading"]))
    story.append(Paragraph(
        "The Level 1 Data Flow Diagram (Fig. 6) illustrates how user-uploaded files and credentials flow through "
        "authentication, cleaning, KPI/ML computation, and safe natural-language querying into persistent stores and visual outputs.",
        styles["Body"],
    ))
    add_figure(story, ASSETS / "fig6_dfd.png", "Fig. 6. Data Flow Diagram (Level 1) of InsightAI", styles)

    story.append(Paragraph("3.5 User Interface Design", styles["SectionHeading"]))
    story.append(Paragraph(
        "The frontend interface combines an obsidian-violet and neon-purple marketing and authentication experience "
        "(featuring glassmorphic cards, floating live telemetry overlays, and 1-Click Demo access) with a structured "
        "multi-view SaaS workspace. Every analytics view supports dark/light mode, loading skeletons, graceful empty states, "
        "error recovery actions, and active dataset switching from the global top navigation bar.",
        styles["Body"],
    ))

    story.append(PageBreak())
    story.append(Paragraph("3.6 Data Design &amp; PostgreSQL Schema Definitions", styles["SectionHeading"]))
    story.append(Paragraph(
        "The relational data model enforces referential integrity via foreign-key constraints with cascading deletes and "
        "composite indexes for fast per-dataset lookup. Tables below document the exact SQLAlchemy 2.0 schema.",
        styles["Body"],
    ))
    for tbl_name, rows in SCHEMA_TABLES:
        story.append(Paragraph(f"Schema Definition: <b>{tbl_name}</b>", styles["TableLabel"]))
        story.append(make_table(rows, [1.35 * inch, 1.15 * inch, 1.55 * inch, 2.45 * inch], styles))
        story.append(Spacer(1, 8))

    add_figure(story, ASSETS / "fig7_er.png", "Fig. 7. Entity-Relationship (E-R) Diagram of InsightAI PostgreSQL Schema", styles)

    story.append(PageBreak())
    story.append(Paragraph("3.7 REST API Contract Specification", styles["SectionHeading"]))
    story.append(Paragraph(
        "InsightAI exposes 22 organized REST endpoints grouped by authentication, dataset management, analytics, "
        "machine learning, AI chat, and PDF reporting. Every private route enforces JWT verification and dataset ownership.",
        styles["Body"],
    ))
    story.append(make_table(API_ENDPOINTS, [2.4 * inch, 0.7 * inch, 3.4 * inch], styles))
