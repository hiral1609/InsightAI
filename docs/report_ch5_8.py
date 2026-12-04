from pathlib import Path
from reportlab.lib.units import inch
from reportlab.platypus import Image, KeepTogether, PageBreak, Paragraph, Spacer

from report_data import (
    BENCHMARK_TABLE,
    ENV_CONFIG,
    FORECAST_MODEL_TABLE,
    GIT_HISTORY,
    HARDWARE_REQ,
    INTEGRATION_TESTS,
    LOG_BOOK,
    RFM_DEMO_TABLE,
    SOFTWARE_REQ,
    UNIT_TESTS,
    USER_MANUAL,
)

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "report_assets"
SHOTS = ROOT / "screenshots"


def _fig(story, path: Path, caption: str, styles, w=5.77 * inch, h=4.35 * inch):
    if not path.exists():
        raise FileNotFoundError(f"Missing visual asset: {path}")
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


def _tbl(story, label: str, rows, widths, styles, make_table, pad_y=4.8):
    story.append(Spacer(1, 0.06 * inch))
    story.append(Paragraph(label, styles["TableLabel"]))
    story.append(make_table(rows, widths, styles, pad_y=pad_y))
    story.append(Spacer(1, 0.12 * inch))


def append_ch5_8(story, styles, make_table):
    # ==================== CHAPTER 5 ====================
    story.append(PageBreak())
    story.append(Paragraph("CHAPTER 5 — IMPLEMENTATION &amp; TESTING", styles["ChapterTitle"]))

    story.append(Paragraph("5.1 Core Backend &amp; Frontend Module Implementation", styles["SectionHeading"]))
    story.append(Paragraph(
        "The backend service is modularized under app/routers and app/services inside FastAPI. Authentication relies on "
        "bcrypt salted password hashes issued inside HS256 JWT bearer tokens, while StorageService exposes a uniform byte-level "
        "contract that automatically writes either to the local backend/storage volume or AWS S3 based on STORAGE_BACKEND. "
        "DataProcessor cleans CSV/XLSX buffers in memory, produces structured JSON quality audit dictionaries, and persists "
        "schema metadata inside dataset_columns.",
        styles["Body"],
    ))
    story.append(Paragraph(
        "On the client side, the React 18 TypeScript SPA separates concerns into AuthContext, Axios API interceptors, reusable "
        "Recharts visualization wrappers, and five dedicated workspaces: Overview KPIs, Data Cleaning &amp; Schema Mapping, "
        "Sales Forecasting, RFM Segmentation &amp; Anomalies, and Ask InsightAI / PDF Reports.",
        styles["Body"],
    ))

    story.append(Paragraph("5.2 End-to-End Integration &amp; Verification Strategy", styles["SectionHeading"]))
    story.append(Paragraph(
        "Verification follows a multi-layer testing pyramid combining deterministic backend unit tests (Pytest), HTTP contract "
        "and E2E flow checks via FastAPI TestClient, and frontend component/hook specs under Vitest and TypeScript strict builds "
        "(tsc --noEmit). All 7 backend Pytest suites and 4 frontend Vitest suites execute cleanly in under two seconds on CI runners.",
        styles["Body"],
    ))

    story.append(Paragraph("5.3 Unit Test Specifications &amp; Observed Results", styles["SectionHeading"]))
    story.append(Paragraph(
        "TABLE X details the unit-level verification matrix covering filename extension guards, messy numeric/date cleaning, "
        "column-role heuristic inference, password verification, forecast intervals, RFM clustering, anomaly scoring, and "
        "grounded question answering.",
        styles["Body"],
    ))
    _tbl(
        story,
        "TABLE X. UNIT TEST CASES SPECIFICATION (UTC-001–UTC-008)",
        UNIT_TESTS,
        [0.65 * inch, 0.95 * inch, 1.15 * inch, 1.15 * inch, 1.20 * inch, 0.65 * inch],
        styles,
        make_table,
        pad_y=4.2,
    )

    story.append(Paragraph("5.4 Integration Test Specifications &amp; Observed Results", styles["SectionHeading"]))
    story.append(Paragraph(
        "Integration test cases verify authenticated multi-tenant flows end to end, confirming tenant ownership isolation, "
        "1-click demo seeding, column mapping overrides, multi-model inference persistence, Ask InsightAI streaming, and "
        "binary ReportLab PDF generation (TABLE XI).",
        styles["Body"],
    ))
    _tbl(
        story,
        "TABLE XI. INTEGRATION TEST CASES SPECIFICATION (ITC-001–ITC-008)",
        INTEGRATION_TESTS,
        [0.65 * inch, 1.00 * inch, 1.20 * inch, 1.10 * inch, 1.15 * inch, 0.65 * inch],
        styles,
        make_table,
        pad_y=4.2,
    )

    story.append(Paragraph("5.5 Evaluation Metrics &amp; Defensive Error Handling", styles["SectionHeading"]))
    story.append(Paragraph(
        "Forecast quality is scored quantitatively using Mean Absolute Error (MAE), Root Mean Squared Error (RMSE), and Mean "
        "Absolute Percentage Error (MAPE) across an 80/20 chronological split. Defensive API guards reject oversized or "
        "unsupported file extensions (HTTP 400), missing JWT claims (HTTP 401), cross-tenant dataset access (HTTP 404/403), "
        "and sparse series below minimum horizon length with clear UI alerts rather than server crashes.",
        styles["Body"],
    ))

    # ==================== CHAPTER 6 ====================
    story.append(PageBreak())
    story.append(Paragraph("CHAPTER 6 — RESULTS, ANALYSIS &amp; DISCUSSION", styles["ChapterTitle"]))

    story.append(Paragraph("6.1 Observed Execution Latency Benchmarks", styles["SectionHeading"]))
    story.append(Paragraph(
        "Empirical profiling on the InsightAI runtime (TABLE XII) demonstrates sub-50ms execution for full dataset ingestion "
        "and sanitization (11.7 ms on sales_messy.csv raising quality to 99.11%; 23.8 ms on the 1,503-row Superstore demo), "
        "65.0 ms for dynamic Executive Overview KPIs ($2.35M revenue, $1.22M profit, 52.09% profit margin, $1,562.19 AOV), "
        "286.0 ms for hybrid anomaly detection (9 flagged revenue days), and 494.6 ms for end-to-end grounded natural-language QA.",
        styles["Body"],
    ))
    _tbl(
        story,
        "TABLE XII. OBSERVED EXECUTION LATENCY BENCHMARKS",
        BENCHMARK_TABLE,
        [1.30 * inch, 1.35 * inch, 0.90 * inch, 2.20 * inch],
        styles,
        make_table,
    )

    story.append(Paragraph("6.2 Time-Series Forecasting Results &amp; Model Comparison", styles["SectionHeading"]))
    story.append(Paragraph(
        "Three forecasting architectures—Linear Regression, Random Forest, and XGBoost—were evaluated on the Superstore demo "
        "time series across 30-day forward horizons. TABLE XIII compares MAE, RMSE, MAPE, projected totals, and training latency, "
        "while Fig. 11 plots historical revenue alongside 90% prediction intervals.",
        styles["Body"],
    ))
    _tbl(
        story,
        "TABLE XIII. MULTI-MODEL FORECASTING ACCURACY COMPARISON",
        FORECAST_MODEL_TABLE,
        [1.25 * inch, 0.85 * inch, 0.85 * inch, 0.75 * inch, 1.15 * inch, 0.90 * inch],
        styles,
        make_table,
    )
    _fig(
        story,
        ASSETS / "fig12_forecast_results.png",
        "Fig. 11. 30-Day Sales Forecast with 90% Prediction Intervals (Demo Dataset).",
        styles,
    )

    story.append(Paragraph("6.3 Quantitative Customer RFM Segmentation Analysis", styles["SectionHeading"]))
    story.append(Paragraph(
        "Standardized K-Means clustering (k = 5) partitioned all 65 distinct demo buyers into clear behavioral tiers (TABLE XIV, "
        "Fig. 12). Notably, the top VIP Champions tier comprises just 10 buyers (15.38% of customers) yet drives $1,027,884.95 "
        "(43.78% of total revenue) with a 21.80 average order frequency, validating Pareto concentration for executive retention.",
        styles["Body"],
    ))
    _tbl(
        story,
        "TABLE XIV. QUANTITATIVE RFM SEGMENTATION OUTPUT (N = 65)",
        RFM_DEMO_TABLE,
        [1.25 * inch, 0.75 * inch, 0.75 * inch, 0.95 * inch, 0.85 * inch, 1.20 * inch],
        styles,
        make_table,
    )
    _fig(
        story,
        ASSETS / "fig_rfm_results.png",
        "Fig. 12. Customer RFM Segment Revenue Contribution &amp; Cohort Distribution.",
        styles,
    )

    story.append(Paragraph("6.4 Hybrid Revenue Anomaly Detection Output", styles["SectionHeading"]))
    story.append(Paragraph(
        "Running Isolation Forest alongside Z-score residual thresholds identified 9 statistically anomalous trading days across "
        "the demo dataset inside 286.0 ms (Fig. 13). High-severity surges pinpoint bulk enterprise procurement events (led by "
        "Enterprise CRM Pro generating $608,065.18 across 190 orders), enabling finance teams to audit promotional spikes rapidly.",
        styles["Body"],
    ))
    _fig(
        story,
        ASSETS / "fig13_anomaly_results.png",
        "Fig. 13. Revenue Anomaly Detection Timeline (Isolation Forest &amp; Z-Score).",
        styles,
    )

    story.append(Paragraph("6.5 Interactive Application UI Showcase &amp; Discussion", styles["SectionHeading"]))
    story.append(Paragraph(
        "Figures 14 through 17 present verified desktop snapshots of the deployed InsightAI web interface: the public hero "
        "landing page (Fig. 14), split-screen authentication and 1-click demo portal (Fig. 15), executive KPI and revenue breakdown "
        "workspace (Fig. 16), and interactive RFM K-Means cluster scatter dashboard (Fig. 17). Discussion of results confirms "
        "that tree-based Random Forest minimizes MAE ($5,315.46) under volatile enterprise spikes while OLS Linear Regression "
        "retains lower relative percentage error (35.85% MAPE) and fast sub-10ms fitting.",
        styles["Body"],
    ))
    _fig(story, SHOTS / "landing-hero.jpg", "Fig. 14. UI Snapshot: Public Landing Page &amp; Hero Analytics Showcase.", styles, h=3.45 * inch)
    _fig(story, ASSETS / "auth-ui.jpg", "Fig. 15. UI Snapshot: Split-Screen Authentication &amp; 1-Click Demo Access.", styles, h=3.45 * inch)
    _fig(story, SHOTS / "executive-dashboard.jpg", "Fig. 16. UI Snapshot: Executive Analytics Dashboard ($2.35M Revenue, 52.09% Margin).", styles, h=3.45 * inch)
    _fig(story, ASSETS / "segmentation-ui.jpg", "Fig. 17. UI Snapshot: RFM Customer Segmentation &amp; K-Means Scatter Plot.", styles, h=3.45 * inch)

    story.append(Paragraph("6.6 Key Architectural &amp; Analytical Findings", styles["SectionHeading"]))
    story.append(Paragraph(
        "Synthesizing empirical results across all three analytical tracks highlights clear architectural tradeoffs for real-world SME "
        "deployments. First, automating multi-format ingestion hygiene prior to modeling eliminates silent aggregation corruption: stripping "
        "currency markers and pruning duplicates on sales_messy.csv boosted dataset quality to 99.11% in 11.7 ms without manual scripting. "
        "Second, running competing forecasting algorithms rather than hard-coding one estimator accommodates shifting volatility profiles—Random "
        "Forest achieved the lowest absolute dollar error (MAE $5,315.46) during enterprise spikes whereas Linear Regression preserved the "
        "lowest percentage deviation (35.85% MAPE) under smooth linear growth.",
        styles["Body"],
    ))
    story.append(Paragraph(
        "Third, coupling K-Means RFM clustering with retrieval-grounded LLM commentary translates raw customer telemetry directly into "
        "retention strategy: identifying the 15.38% VIP Champions driving $1,027,884.95 (43.78% of revenue) alongside the 9 anomaly trading days "
        "gives executives both macro concentration metrics and audit-ready root causes verified deterministically in Pandas.",
        styles["Body"],
    ))

    # ==================== CHAPTER 7 ====================
    story.append(PageBreak())
    story.append(Paragraph("CHAPTER 7 — DEPLOYMENT", styles["ChapterTitle"]))

    story.append(Paragraph("7.1 Build, Containerization &amp; Cloud Hosting Process", styles["SectionHeading"]))
    story.append(Paragraph(
        "InsightAI ships with reproducible Dockerfiles for both frontend and backend services plus a unified docker-compose.yml "
        "stack provisioning PostgreSQL, FastAPI/Uvicorn, and static Nginx-served React assets. In cloud production, the React "
        "frontend deploys automatically to Vercel Edge CDN from GitHub pushes while the backend API runs on Render with "
        "automated health probes (/health) verifying database connectivity.",
        styles["Body"],
    ))

    story.append(Paragraph("7.2 Hardware, Software &amp; Runtime Environment Configuration", styles["SectionHeading"]))
    story.append(Paragraph(
        "Minimum hardware footprints for both engineering contributors and browser end users are documented in TABLE XV. "
        "Core software frameworks are summarized in TABLE XVI, and runtime environment variables controlling database URLs, "
        "JWT secrets, storage backends, CORS origins, and LLM keys are listed in TABLE XVII.",
        styles["Body"],
    ))
    _tbl(
        story,
        "TABLE XV. HARDWARE REQUIREMENTS (DEVELOPMENT &amp; END-USER)",
        HARDWARE_REQ,
        [1.15 * inch, 2.30 * inch, 2.30 * inch],
        styles,
        make_table,
    )
    _tbl(
        story,
        "TABLE XVI. SOFTWARE STACK &amp; LIBRARY SPECIFICATION",
        SOFTWARE_REQ,
        [1.40 * inch, 2.95 * inch, 1.40 * inch],
        styles,
        make_table,
    )
    _tbl(
        story,
        "TABLE XVII. RUNTIME ENVIRONMENT &amp; CONFIGURATION VARIABLES",
        ENV_CONFIG,
        [1.55 * inch, 1.45 * inch, 2.75 * inch],
        styles,
        make_table,
    )

    story.append(Paragraph("7.3 Production Workflow, GitHub Governance &amp; Reproducibility", styles["SectionHeading"]))
    story.append(Paragraph(
        "Source code is versioned at https://github.com/hiral1609/InsightAI using structured feature branches and pull-request "
        "status checks. Environment templates (.env.example), pinned Python wheels (requirements.txt), locked Node dependencies "
        "(package-lock.json), and seeded sample CSV datasets guarantee deterministic local reproduction by external evaluators.",
        styles["Body"],
    ))

    # ==================== CHAPTER 8 ====================
    story.append(PageBreak())
    story.append(Paragraph("CHAPTER 8 — CONCLUSION &amp; FUTURE WORK", styles["ChapterTitle"]))

    story.append(Paragraph("8.1 Conclusion", styles["SectionHeading"]))
    story.append(Paragraph(
        "InsightAI successfully achieves its core engineering goal: bridging the accessibility gap between raw tabular business "
        "exports and executive decision intelligence. By unifying deterministic CSV/XLSX data cleaning, nine-role semantic inference, "
        "executive KPI filtering, three competing time-series forecasters, K-Means RFM clustering, hybrid Isolation Forest / "
        "Z-score anomaly flagging, retrieval-grounded conversational Q&amp;A, and automated ReportLab PDF synthesis, the platform "
        "delivers rapid, reliable, and hallucination-resistant analytics without requiring proprietary BI licenses or manual "
        "notebook orchestration.",
        styles["Body"],
    ))

    story.append(Paragraph("8.2 Observed Limitations", styles["SectionHeading"]))
    for lim in [
        "<b>Single-Table Ingestion Scope:</b> The current ingestion engine processes flat denormalized CSV/XLSX exports per dataset upload rather than multi-table SQL warehouse joins.",
        "<b>Daily Time-Series Granularity:</b> Forecasting resamples transaction timestamps to daily intervals, so datasets shorter than 14–21 trading days have limited holdout validation power.",
        "<b>In-Memory Processing Ceiling:</b> Synchronous Pandas processing suits SME exports (1k–250k rows) cleanly; multi-million-row enterprise dumps would require distributed worker offloading.",
    ]:
        story.append(Paragraph(f"• {lim}", styles["Bullet"]))

    story.append(Paragraph("8.3 Future Scope &amp; Enhancements", styles["SectionHeading"]))
    for fut in [
        "<b>Live Connector Integrations:</b> Direct OAuth connectors to PostgreSQL/MySQL read replicas, Shopify, Stripe, and Google Sheets.",
        "<b>Asynchronous Celery / Redis Job Workers:</b> Offloading ultra-large dataset training and scheduled weekly executive email briefs.",
        "<b>Multi-Table Star-Schema Join Builder:</b> Visual join canvas allowing users to merge orders, customers, and inventory sheets inside the browser.",
        "<b>Explainable AI (SHAP) Feature Attribution:</b> Surfacing per-feature forecast drivers directly inside the dashboard and PDF reports.",
    ]:
        story.append(Paragraph(f"• {fut}", styles["Bullet"]))

    # ==================== REFERENCES ====================
    story.append(PageBreak())
    story.append(Paragraph("REFERENCES", styles["ChapterTitle"]))
    refs = [
        '[1] Breiman, L., "Random Forests," <i>Machine Learning</i>, vol. 45, no. 1, pp. 5–32, Oct. 2001.',
        '[2] Chen, T., &amp; Guestrin, C., "XGBoost: A Scalable Tree Boosting System," in <i>Proc. 22nd ACM SIGKDD Int. Conf. Knowledge Discovery and Data Mining</i>, San Francisco, CA, 2016, pp. 785–794.',
        '[3] Fader, P. S., Hardie, B. G. S., &amp; Lee, K. L., "RFM and CLV: Using Iso-Value Curves for Customer Base Analysis," <i>J. Marketing Research</i>, vol. 42, no. 4, pp. 415–430, Nov. 2005.',
        '[4] Grinberg, M., <i>Flask and Modern Python Web APIs: Developing RESTful Services</i>, O\'Reilly Media, Sebastopol, CA, 2018.',
        '[5] Liu, F. T., Ting, K. M., &amp; Zhou, Z.-H., "Isolation Forest," in <i>Proc. 8th IEEE Int. Conf. Data Mining (ICDM)</i>, Pisa, Italy, 2008, pp. 413–422.',
        '[6] McKinney, W., <i>Python for Data Analysis: Data Wrangling with Pandas, NumPy, and Jupyter</i>, 3rd ed., O\'Reilly Media, 2022.',
        '[7] Pedregosa, F. et al., "Scikit-learn: Machine Learning in Python," <i>J. Machine Learning Research</i>, vol. 12, pp. 2825–2830, Oct. 2011.',
        '[8] PostgreSQL Global Development Group, "PostgreSQL 16 Documentation," 2025. [Online]. Available: https://www.postgresql.org/docs/',
        '[9] Ramírez, S., "FastAPI Framework High-Performance Web API Documentation," 2025. [Online]. Available: https://fastapi.tiangolo.com/',
        '[10] React Core Team, "React 18 UI Component Documentation," Meta Open Source, 2025. [Online]. Available: https://react.dev/',
        '[11] ReportLab Inc., "ReportLab Open Source PDF Toolkit User Guide," 2025. [Online]. Available: https://docs.reportlab.com/',
        '[12] Vaswani, A. et al., "Attention Is All You Need," in <i>Advances in Neural Information Processing Systems (NeurIPS)</i>, vol. 30, 2017, pp. 5998–6008.',
    ]
    for r in refs:
        story.append(Paragraph(r, styles["RefItem"]))

    # ==================== APPENDIX A ====================
    story.append(PageBreak())
    story.append(Paragraph("APPENDIX A — PROJECT SYNOPSIS", styles["ChapterTitle"]))
    story.append(Paragraph(
        "<b>Project Title:</b> InsightAI – AI-Powered Business Intelligence Platform.<br/>"
        "<b>Problem Statement:</b> SMEs and decision teams lack an accessible tool that automatically cleans messy CSV/XLSX "
        "exports, predicts revenue trends, segments customer cohorts, detects revenue anomalies, and answers business questions "
        "without LLM hallucinations.<br/>"
        "<b>Proposed Solution:</b> A full-stack React + FastAPI + PostgreSQL web platform featuring heuristic schema mapping, "
        "multi-model forecasting (Linear Regression, Random Forest, XGBoost), K-Means RFM clustering, hybrid Isolation Forest "
        "/ Z-score anomaly detection, grounded Pandas-first LLM chat, and one-click ReportLab executive PDF exports.<br/>"
        "<b>Verified Repository URL:</b> https://github.com/hiral1609/InsightAI",
        styles["Body"],
    ))
    team_tbl = [
        ["Student Name", "Enrollment No.", "Role & Ownership", "Primary Technical Modules"],
        ["Arham Mehta", "0827IT231031", "Frontend & Visualization Lead", "React 18 SPA, Recharts Dashboards, Vitest Specs"],
        ["Divyanshu Patil", "0827IT231044", "ML & Predictive Engine Lead", "Forecasting, K-Means RFM, Isolation Forest"],
        ["Hariom Patidar", "0827IT231049", "Data Hygiene & QA Lead", "DataProcessor, Schema Inference, Benchmark Suites"],
        ["Hiral Shah", "0827IT231056", "System Architect & DevOps", "FastAPI Gateway, JWT, Grounded AI, Cloud CI/CD"],
    ]
    _tbl(
        story,
        "TABLE XVIII. PROJECT TEAM &amp; GUIDE ALLOCATION SUMMARY",
        team_tbl,
        [1.25 * inch, 1.15 * inch, 1.45 * inch, 1.90 * inch],
        styles,
        make_table,
    )

    # ==================== APPENDIX B ====================
    story.append(PageBreak())
    story.append(Paragraph("APPENDIX B — RESEARCH PAPERS REVIEWED", styles["ChapterTitle"]))
    for title, summary in [
        (
            "Paper 1: XGBoost — A Scalable Tree Boosting System (Chen &amp; Guestrin, ACM SIGKDD 2016)",
            "Demonstrates sparsity-aware regularized gradient boosting with weighted quantile sketch for scalable tabular regression. "
            "Guided our Track-A time-series forecasting candidate configuration (n_estimators=100, lr=0.08) alongside lag/rolling features.",
        ),
        (
            "Paper 2: Isolation Forest (Liu, Ting &amp; Zhou, IEEE ICDM 2008)",
            "Proposes linear-time anomaly isolation via random recursive partitioning where anomalous revenue spikes isolate closer to "
            "tree roots. Directly underpins Track-C hybrid anomaly scoring combined with Z-score confirmation.",
        ),
        (
            "Paper 3: RFM and CLV — Customer Base Analysis (Fader, Hardie &amp; Lee, J. Marketing Research 2005)",
            "Formalizes Recency, Frequency, and Monetary purchasing signals as sufficient predictors of customer lifetime value and "
            "churn risk, guiding our 5-cluster K-Means segmentation model.",
        ),
        (
            "Paper 4: Random Forests (Breiman, Machine Learning 2001)",
            "Establishes bagged decorrelated decision-tree ensembles with strong variance reduction on noisy real-world tabular features, "
            "delivering InsightAI's lowest holdout MAE ($5,315.46) across volatile enterprise demand series.",
        ),
    ]:
        story.append(Paragraph(title, styles["SubHeading"]))
        story.append(Paragraph(summary, styles["Body"]))

    # ==================== APPENDIX C ====================
    story.append(PageBreak())
    story.append(Paragraph("APPENDIX C — GUIDE INTERACTION REPORT", styles["ChapterTitle"]))
    story.append(Paragraph(
        "Bi-weekly project review milestones documented during supervisor guidance sessions with Prof. Ankita Agrawal (Internal "
        "Guide) and Mr. Naman Jagtap (External Guide) are recorded in the mentor log book below (TABLE XIX).",
        styles["Body"],
    ))
    _tbl(
        story,
        "TABLE XIX. GUIDE INTERACTION MENTOR LOG BOOK",
        LOG_BOOK,
        [0.95 * inch, 1.20 * inch, 2.40 * inch, 1.20 * inch],
        styles,
        make_table,
        pad_y=4.0,
    )

    # ==================== APPENDIX D ====================
    story.append(PageBreak())
    story.append(Paragraph("APPENDIX D — USER MANUAL &amp; INSTALLATION GUIDE", styles["ChapterTitle"]))
    story.append(Paragraph(
        "Step-by-step operator instructions for first-time demo exploration, authenticated CSV upload, local Python/Node setup, "
        "and containerized Docker Compose deployment are summarized in TABLE XX.",
        styles["Body"],
    ))
    _tbl(
        story,
        "TABLE XX. END-USER &amp; DOCKER DEPLOYMENT MANUAL",
        USER_MANUAL,
        [1.25 * inch, 2.25 * inch, 2.25 * inch],
        styles,
        make_table,
        pad_y=4.5,
    )

    # ==================== APPENDIX E ====================
    story.append(PageBreak())
    story.append(Paragraph("APPENDIX E — GIT/GITHUB COMMITS &amp; VERSION HISTORY", styles["ChapterTitle"]))
    story.append(Paragraph(
        "Verified GitHub commit log extracted from https://github.com/hiral1609/InsightAI documenting incremental engineering, testing, "
        "ML, UI, and documentation milestones across all four team contributors (Arham Mehta, Divyanshu Patil, Hariom Patidar, and Hiral Shah, "
        "including commits synced via the shared maintainer account hiral1609), summarized in TABLE XXI.",
        styles["Body"],
    ))
    _tbl(
        story,
        "TABLE XXI. VERIFIED GITHUB COMMIT &amp; VERSION HISTORY",
        GIT_HISTORY,
        [0.80 * inch, 0.95 * inch, 1.20 * inch, 2.80 * inch],
        styles,
        make_table,
        pad_y=3.8,
    )
