from pathlib import Path
from reportlab.lib.units import inch
from reportlab.platypus import Image, PageBreak, Paragraph, Spacer
from report_data import (
    DB_API_SUMMARY, FUNCTIONAL_REQ, GIT_HISTORY, HARDWARE_REQ,
    INTEGRATION_TESTS, LOG_BOOK, SOFTWARE_REQ, UNIT_TESTS, USE_CASES, USER_MANUAL,
)

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "report_assets"
SHOTS = ROOT / "screenshots"


def add_figure(story, img_path: Path, caption: str, styles, width=6.1 * inch, height=3.2 * inch):
    if img_path.exists():
        img = Image(str(img_path), width=width, height=height, kind="proportional")
        img.hAlign = "CENTER"
        story.append(Spacer(1, 5))
        story.append(img)
        story.append(Paragraph(caption, styles["Caption"]))


def append_body_chapters(story, styles, make_table, next_template):
    story.append(next_template("Body"))
    story.append(PageBreak())
    story.append(Paragraph("Chapter 1: INTRODUCTION", styles["ChapterTitle"]))
    story.append(Paragraph(
        "Modern enterprises and growing e-commerce or SaaS teams rely heavily on transactional data to guide "
        "pricing, inventory, marketing, and customer retention. However, raw exports from billing systems and "
        "spreadsheets frequently contain inconsistent formatting, missing values, duplicates, and varied column "
        "naming conventions. <b>InsightAI</b> bridges the gap between raw spreadsheets and executive-grade predictive "
        "business intelligence inside a unified SaaS web platform.",
        styles["Body"],
    ))
    story.append(Paragraph("1.1 Rationale", styles["SectionHeading"]))
    for b in [
        "<b>Automated Data Readiness:</b> Eliminates repetitive manual spreadsheet cleanup by handling duplicates, currency symbols, and schema detection automatically.",
        "<b>Unified Predictive ML:</b> Brings forecasting (XGBoost, Random Forest), customer segmentation (K-Means RFM), and anomaly detection (Isolation Forest) into one interface.",
        "<b>Grounded AI Accessibility:</b> Enables non-technical stakeholders to ask natural-language questions through Ask InsightAI without SQL knowledge or hallucinated figures.",
        "<b>Cloud-Native &amp; Cost-Effective:</b> Built with open-source frameworks, containerized with Docker, and deployable on Vercel, Render, or AWS EC2/S3.",
    ]:
        story.append(Paragraph(f"• {b}", styles["Bullet"]))

    story.append(Paragraph("1.2 Existing System", styles["SectionHeading"]))
    story.append(Paragraph(
        "Conventional BI workflows either rely on manual Excel pivot tables—which lack automated forecasting, "
        "clustering, and anomaly alerts—or enterprise tools that demand paid per-seat licenses, dedicated data engineers, "
        "and complex warehouse setup before producing a single chart.",
        styles["Body"],
    ))

    story.append(Paragraph("1.3 Problem Formulation", styles["SectionHeading"]))
    story.append(Paragraph(
        "The core problem addressed by InsightAI is: <i>How can businesses upload heterogeneous sales spreadsheets "
        "and automatically receive cleaned data, live KPIs, accurate forecasts, RFM customer segments, anomaly alerts, "
        "natural-language answers, and executive PDF reports without risking AI-fabricated statistics or arbitrary code execution?</i>",
        styles["Body"],
    ))

    story.append(Paragraph("1.4 Proposed System", styles["SectionHeading"]))
    story.append(Paragraph(
        "InsightAI implements a deterministic Python processing and analytics layer paired with an ML suite and "
        "a safe query-routing AI assistant. Statistics are always computed in Pandas and NumPy before being summarized "
        "by either a configured LLM provider or the built-in rule-based engine.",
        styles["Body"],
    ))
    add_figure(story, ASSETS / "fig1_block_diagram.png", "Fig. 1. Block Diagram of InsightAI End-to-End Pipeline", styles)

    story.append(Paragraph("1.5 Objectives", styles["SectionHeading"]))
    for b in [
        "Build a responsive SaaS web platform with JWT authentication and user-level dataset isolation.",
        "Automate CSV/XLS/XLSX validation, cleaning, missing-value handling, and intelligent column role detection.",
        "Provide interactive Recharts dashboards with date, category, region, and granularity filters.",
        "Implement sales forecasting (7/30/90 days), K-Means RFM customer segmentation, and Isolation Forest anomaly detection.",
        "Deliver grounded AI insights, Ask InsightAI chat, downloadable PDF reports, CI/CD, and cloud deployment.",
    ]:
        story.append(Paragraph(f"• {b}", styles["Bullet"]))

    story.append(Paragraph("1.6 Contribution of the Project", styles["SectionHeading"]))
    story.append(Paragraph("1.6.1 Market Potential", styles["SubHeading"]))
    story.append(Paragraph("Serves SMEs, D2C retail teams, SaaS founders, and analysts seeking instant BI and ML analytics.", styles["Body"]))
    story.append(Paragraph("1.6.2 Innovativeness", styles["SubHeading"]))
    story.append(Paragraph("Combines deterministic Python analytics grounding with multi-model forecasting, RFM clustering, and safe natural-language querying.", styles["Body"]))
    story.append(Paragraph("1.6.3 Usefulness", styles["SubHeading"]))
    story.append(Paragraph("Reduces reporting cycles from days to seconds while producing board-ready PDF exports.", styles["Body"]))

    story.append(Paragraph("1.7 Report Organization", styles["SectionHeading"]))
    story.append(Paragraph(
        "Chapter 2 covers Requirement Engineering; Chapter 3 details System Architecture and Data Design; "
        "Chapter 4 explains Implementation Algorithms and Testing; Chapter 5 presents Results and Live Snapshots; "
        "and Chapter 6 concludes with Future Scope, followed by References and Appendices A–D.",
        styles["Body"],
    ))

    story.append(PageBreak())
    story.append(Paragraph("Chapter 2: REQUIREMENT ENGINEERING", styles["ChapterTitle"]))
    story.append(Paragraph("2.1 Feasibility Study (Technical, Economical, Operational)", styles["SectionHeading"]))
    story.append(Paragraph(
        "<b>Technical Feasibility:</b> Mature open-source Python (FastAPI, Pandas, Scikit-learn, XGBoost) and TypeScript "
        "(React, Vite, Recharts) ecosystems run cleanly on standard hardware and free-tier cloud containers.<br/>"
        "<b>Economical Feasibility:</b> Zero software licensing cost; fallback rule-based AI requires no paid LLM API key.<br/>"
        "<b>Operational Feasibility:</b> 1-Click Demo Workspace, drag-and-drop upload, and responsive UI enable immediate adoption.",
        styles["Body"],
    ))
    story.append(Paragraph("2.2 Requirement Collection &amp; Analysis", styles["SectionHeading"]))
    story.append(Paragraph(
        "Requirements were gathered around real-world retail and SaaS analyst workflows—supporting flexible column names "
        "(e.g., revenue vs. total_amount, order_date vs. transaction_date), multi-tenant data isolation, and background task tracking.",
        styles["Body"],
    ))
    story.append(Paragraph("2.3 Functional &amp; Non-Functional Requirements", styles["SectionHeading"]))
    story.append(Paragraph("TABLE I HARDWARE REQUIREMENTS", styles["TableLabel"]))
    story.append(make_table(HARDWARE_REQ, [1.3 * inch, 2.6 * inch, 2.6 * inch], styles))
    story.append(Spacer(1, 8))
    story.append(Paragraph("TABLE II SOFTWARE REQUIREMENTS", styles["TableLabel"]))
    story.append(make_table(SOFTWARE_REQ, [1.5 * inch, 3.6 * inch, 1.4 * inch], styles))
    story.append(Spacer(1, 8))
    story.append(Paragraph("TABLE III FUNCTIONAL REQUIREMENTS (FR1 – FR15)", styles["TableLabel"]))
    story.append(make_table(FUNCTIONAL_REQ, [0.8 * inch, 5.7 * inch], styles))
    story.append(Spacer(1, 6))
    story.append(Paragraph(
        "<b>Non-Functional Requirements:</b> NFR1 (Real-time responsiveness &amp; lazy route code splitting), "
        "NFR2 (Deterministic accuracy &amp; zero hallucination), NFR3 (JWT + bcrypt security &amp; 50 MB upload cap), "
        "NFR4 (Cross-browser mobile &amp; desktop responsiveness), NFR5 (Dockerized portability).",
        styles["Body"],
    ))
    story.append(Paragraph("2.5 Use-Case Diagram &amp; Descriptions", styles["SectionHeading"]))
    add_figure(story, ASSETS / "fig2_usecase.png", "Fig. 2. Use Case Diagram of InsightAI", styles)
    story.append(make_table(USE_CASES, [1.1 * inch, 2.1 * inch, 0.8 * inch, 1.2 * inch, 1.3 * inch], styles))

    story.append(PageBreak())
    story.append(Paragraph("Chapter 3: ANALYSIS, CONCEPTUAL DESIGN &amp; TECHNICAL ARCHITECTURE", styles["ChapterTitle"]))
    story.append(Paragraph("3.1 Technical Architecture", styles["SectionHeading"]))
    story.append(Paragraph(
        "InsightAI follows a decoupled multi-tier architecture separating the React SPA presentation layer, "
        "FastAPI REST &amp; rate-limiting middleware, Pandas/ML processing engines, Celery/Redis asynchronous workers, "
        "PostgreSQL relational metadata store, and Local/AWS S3 object storage.",
        styles["Body"],
    ))
    add_figure(story, ASSETS / "fig3_architecture.png", "Fig. 3. Multi-Tier Technical Architecture of InsightAI", styles)
    story.append(Paragraph("3.2 Sequence Diagram", styles["SectionHeading"]))
    add_figure(story, ASSETS / "fig4_sequence.png", "Fig. 4. Sequence Diagram: Dataset Upload, Cleaning, ML Analysis &amp; Dashboard", styles)
    story.append(Paragraph("3.3 Class &amp; Service Module Diagram", styles["SectionHeading"]))
    add_figure(story, ASSETS / "fig5_class.png", "Fig. 5. Class &amp; Service Module Diagram of InsightAI", styles)
    story.append(Paragraph("3.4 Data Flow Diagram (DFD)", styles["SectionHeading"]))
    add_figure(story, ASSETS / "fig6_dfd.png", "Fig. 6. Data Flow Diagram (Level 1) of InsightAI", styles)
    story.append(Paragraph("3.5 User Interface Design", styles["SectionHeading"]))
    story.append(Paragraph(
        "The UI adopts an obsidian-violet and royal-purple modern SaaS aesthetic on the Landing and Split-Screen Auth pages, "
        "paired with a responsive sidebar workspace supporting light/dark themes, loading skeletons, empty/error states, "
        "toast notifications, and interactive Recharts visualizations.",
        styles["Body"],
    ))
    story.append(Paragraph("3.6 Data Design &amp; Entity-Relationship (E-R) Diagram", styles["SectionHeading"]))
    story.append(Paragraph(
        "PostgreSQL stores normalized entities: <b>users</b>, <b>datasets</b>, <b>dataset_columns</b>, "
        "<b>analytics_results</b>, and <b>reports</b>, managed via SQLAlchemy 2.0 ORM and Alembic migrations.",
        styles["Body"],
    ))
    add_figure(story, ASSETS / "fig7_er.png", "Fig. 7. Entity-Relationship (E-R) Diagram of InsightAI PostgreSQL Schema", styles)

    story.append(PageBreak())
    story.append(Paragraph("Chapter 4: IMPLEMENTATION &amp; TESTING", styles["ChapterTitle"]))
    story.append(Paragraph("4.1 Methodology &amp; Proposed Algorithms", styles["SectionHeading"]))
    story.append(Paragraph(
        "InsightAI was built using an Iterative Phased Methodology (Foundation → Ingestion → Analytics → ML → AI Chat → Reports → DevOps). "
        "Key algorithms include:",
        styles["Body"],
    ))
    for alg in [
        "<b>Automated Cleaning &amp; Role Detection:</b> Strips currency symbols, drops empty/duplicate rows, imputes medians/unknowns, parses mixed timestamps, and maps columns via priority keyword heuristics.",
        "<b>Sales Forecasting:</b> Aggregates daily revenue, extracts calendar &amp; cyclical features (day-of-week sin/cos), evaluates validation MAE/RMSE/MAPE across XGBoost, Random Forest, Linear Regression, and Moving Average, and projects 90% prediction intervals.",
        "<b>RFM Customer Segmentation:</b> Computes Recency, Frequency, and Monetary features per customer, standardizes scales, fits K-Means clustering, and ranks clusters into VIP, Loyal, Potential, At-Risk, and Lost cohorts.",
        "<b>Anomaly Detection:</b> Applies Isolation Forest over daily revenue, order counts, and average order value (with Z-score/IQR statistical fallbacks) and scores deviation severity.",
        "<b>Grounded Ask InsightAI:</b> Routes user intent to approved Python calculations without arbitrary SQL/Python execution, returning verified figures and chart payloads.",
    ]:
        story.append(Paragraph(f"• {alg}", styles["Bullet"]))

    story.append(Paragraph("4.2 Implementation Approach &amp; Testing", styles["SectionHeading"]))
    story.append(Paragraph("TABLE IV UNIT TEST CASES (UTC-001 – UTC-006)", styles["TableLabel"]))
    story.append(make_table(UNIT_TESTS, [0.75 * inch, 1.1 * inch, 1.55 * inch, 1.35 * inch, 1.15 * inch, 0.6 * inch], styles))
    story.append(Spacer(1, 8))
    story.append(Paragraph("TABLE V INTEGRATION TEST CASES (ITC-001 – ITC-006)", styles["TableLabel"]))
    story.append(make_table(INTEGRATION_TESTS, [0.75 * inch, 1.1 * inch, 1.65 * inch, 1.3 * inch, 1.1 * inch, 0.6 * inch], styles))

    story.append(PageBreak())
    story.append(Paragraph("Chapter 5: RESULTS &amp; DISCUSSION", styles["ChapterTitle"]))
    story.append(Paragraph("5.1 User Interface Representation &amp; Working Modules", styles["SectionHeading"]))
    story.append(Paragraph(
        "The deployed platform integrates nine workspace modules—Executive Dashboard, Upload Data, Forecasting, "
        "Segmentation, Anomalies, Ask InsightAI, Reports, Dataset History, and Profile—connected live to the FastAPI "
        "and PostgreSQL backend.",
        styles["Body"],
    ))
    story.append(Paragraph("5.2 Snapshots of Live System", styles["SectionHeading"]))
    add_figure(story, SHOTS / "landing-hero.jpg", "Fig. 8. UI Snapshot: InsightAI Landing Page Hero", styles, width=6.1 * inch, height=3.05 * inch)
    add_figure(story, SHOTS / "executive-dashboard.jpg", "Fig. 9. UI Snapshot: Executive Analytics Dashboard ($2.35M Demo Dataset)", styles, width=6.1 * inch, height=3.05 * inch)
    add_figure(story, ASSETS / "segmentation-ui.jpg", "Fig. 10. UI Snapshot: RFM Customer Segmentation View", styles, width=6.1 * inch, height=3.05 * inch)
    add_figure(story, ASSETS / "auth-ui.jpg", "Fig. 11. UI Snapshot: Split-Screen Authentication &amp; Demo Workspace", styles, width=6.1 * inch, height=3.05 * inch)

    story.append(Paragraph("5.3 Database &amp; API Summary", styles["SectionHeading"]))
    story.append(Paragraph("TABLE VI POSTGRESQL DATABASE TABLES &amp; REST API SUMMARY", styles["TableLabel"]))
    story.append(make_table(DB_API_SUMMARY, [1.4 * inch, 2.9 * inch, 2.2 * inch], styles))

    story.append(Paragraph("5.4 Final Findings", styles["SectionHeading"]))
    story.append(Paragraph(
        "On the 1,503-row demo dataset (65 customers), InsightAI accurately computed $2.35M revenue, $1.22M profit "
        "(52.09% avg margin), 6,331 units, and $1,562.19 AOV, segmented customers across 5 RFM tiers, flagged "
        "anomalous revenue spikes/drops, and generated downloadable PDF reports. All 7 backend Pytest suites, 4 frontend "
        "Vitest unit tests, and Ruff lint checks passed with zero errors.",
        styles["Body"],
    ))

    story.append(PageBreak())
    story.append(Paragraph("Chapter 6: CONCLUSION &amp; FUTURE SCOPE", styles["ChapterTitle"]))
    story.append(Paragraph("6.1 Conclusion", styles["SectionHeading"]))
    story.append(Paragraph(
        "InsightAI successfully delivers a production-grade AI-powered Business Intelligence platform that turns "
        "raw CSV and Excel datasets into actionable KPIs, ML sales forecasts, RFM customer segments, anomaly alerts, "
        "grounded natural-language answers, and executive PDF reports. Containerized DevOps and live cloud deployment "
        "on Vercel and Render validate its end-to-end engineering readiness.",
        styles["Body"],
    ))
    story.append(Paragraph("6.2 Future Scope", styles["SectionHeading"]))
    for f in [
        "Direct live connectors for PostgreSQL, MySQL, Shopify, and Stripe webhooks.",
        "Multi-user team workspaces with shared dashboards and granular RBAC permissions.",
        "Automated weekly scheduled email and Slack KPI anomaly digests.",
        "Custom drag-and-drop executive report templates and scheduled PDF exports.",
    ]:
        story.append(Paragraph(f"• {f}", styles["Bullet"]))

    story.append(PageBreak())
    story.append(Paragraph("REFERENCES", styles["ChapterTitle"]))
    refs = [
        "1. Ramírez, S. (2024). FastAPI Framework Documentation. https://fastapi.tiangolo.com/",
        "2. Pedregosa, F., et al. (2011). Scikit-learn: Machine Learning in Python. Journal of Machine Learning Research, 12, 2825–2830.",
        "3. Chen, T., &amp; Guestrin, C. (2016). XGBoost: A Scalable Tree Boosting System. ACM SIGKDD, 785–794.",
        "4. Liu, F. T., Ting, K. M., &amp; Zhou, Z.-H. (2008). Isolation Forest. IEEE ICDM, 413–422.",
        "5. McKinney, W. (2010). Data Structures for Statistical Computing in Python (Pandas). SciPy Proceedings.",
        "6. Meta Platforms. (2024). React Documentation. https://react.dev/",
        "7. Recharts Contributors. (2024). Recharts Composable Charting Library. https://recharts.org/",
        "8. Bayer, M. (2024). SQLAlchemy 2.0 ORM Documentation. https://www.sqlalchemy.org/",
        "9. ReportLab Inc. (2024). ReportLab PDF Library User Guide. https://www.reportlab.com/",
        "10. Celery Project. (2024). Distributed Task Queue Documentation. https://docs.celeryq.dev/",
    ]
    for r in refs:
        story.append(Paragraph(r, styles["Body"]))

    story.append(PageBreak())
    story.append(Paragraph("Appendix A: Project Synopsis", styles["ChapterTitle"]))
    story.append(Paragraph(
        "<b>Title:</b> InsightAI – AI-Powered Business Intelligence Platform<br/>"
        "<b>Department:</b> Information Technology, Acropolis Institute of Technology &amp; Research, Indore<br/>"
        "<b>Objective:</b> Provide an automated SaaS platform for spreadsheet cleaning, BI KPI dashboards, "
        "XGBoost sales forecasting, K-Means RFM customer segmentation, Isolation Forest anomaly detection, "
        "grounded AI chat (Ask InsightAI), and PDF executive reporting.<br/>"
        "<b>Project Group:</b> Hiral Shah (0827IT231056) | Arham Mehta (0827IT231031) | Divyanshu Patil (0827IT231044) | Hariom Patidar (0827IT231049)",
        styles["Body"],
    ))

    story.append(PageBreak())
    story.append(Paragraph("Appendix B: Guide Interaction Report (Project Log Book)", styles["ChapterTitle"]))
    story.append(Paragraph("TABLE VII PROJECT LOG BOOK", styles["TableLabel"]))
    story.append(make_table(LOG_BOOK, [0.95 * inch, 1.45 * inch, 2.9 * inch, 1.2 * inch], styles))

    story.append(PageBreak())
    story.append(Paragraph("Appendix C: User Manual &amp; Live Access", styles["ChapterTitle"]))
    story.append(Paragraph(
        "<b>Live Web App (Vercel):</b> https://insight-ai-opal-five.vercel.app<br/>"
        "<b>Live Backend API Docs (Render):</b> https://insightai-backend-xcbq.onrender.com/docs",
        styles["Body"],
    ))
    story.append(Paragraph("TABLE VIII USER MANUAL OPERATIONS", styles["TableLabel"]))
    story.append(make_table(USER_MANUAL, [1.3 * inch, 3.0 * inch, 2.2 * inch], styles))

    story.append(PageBreak())
    story.append(Paragraph("Appendix D: Git / GitHub Commits &amp; Version History", styles["ChapterTitle"]))
    story.append(Paragraph("<b>Repository:</b> https://github.com/hiral1609/InsightAI", styles["Body"]))
    story.append(Paragraph("TABLE IX GITHUB COMMIT HISTORY", styles["TableLabel"]))
    story.append(make_table(GIT_HISTORY, [0.85 * inch, 0.95 * inch, 0.95 * inch, 3.75 * inch], styles))
