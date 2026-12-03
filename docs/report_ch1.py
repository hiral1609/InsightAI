from pathlib import Path
from reportlab.lib.units import inch
from reportlab.platypus import Image, PageBreak, Paragraph, Spacer
from report_data import COMPARISON_TABLE

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "report_assets"


def add_figure(story, img_path: Path, caption: str, styles, width=6.1 * inch, height=3.1 * inch):
    if img_path.exists():
        img = Image(str(img_path), width=width, height=height, kind="proportional")
        img.hAlign = "CENTER"
        story.append(Spacer(1, 6))
        story.append(img)
        story.append(Paragraph(caption, styles["Caption"]))


def append_ch1(story, styles, make_table, next_template):
    story.append(next_template("Body"))
    story.append(PageBreak())
    story.append(Paragraph("Chapter 1: INTRODUCTION", styles["ChapterTitle"]))

    story.append(Paragraph("1.1 Rationale &amp; Business Context", styles["SectionHeading"]))
    story.append(Paragraph(
        "The discipline of Business Intelligence (BI) has undergone a structural transformation over the past decade, "
        "shifting from retrospective, manually curated spreadsheet summaries to real-time, predictive decision-support "
        "systems. Small and mid-sized enterprises (SMEs), direct-to-consumer e-commerce operators, SaaS businesses, and "
        "regional retail distributors generate substantial transactional event logs on a daily basis—capturing line-item "
        "revenue, cost-derived profit margins, unit volumes, geographic sales territories, product taxonomies, and "
        "longitudinal customer purchase histories. Yet despite this wealth of raw operational evidence, converting messy "
        "CSV and Microsoft Excel spreadsheets into trustworthy, forward-looking intelligence remains prohibitively difficult "
        "for organizations lacking dedicated data engineering teams.",
        styles["Body"],
    ))
    story.append(Paragraph(
        "In typical mid-market workflows, commercial operations staff export fragmented reports from point-of-sale tools, "
        "CRM databases, or accounting packages containing inconsistent header capitalization, formatted currency symbols "
        "such as dollar signs and thousand-separator commas, duplicate transaction identifiers, non-standard date strings, "
        "and sparse null entries across quantity or profit columns. Reconciling these anomalies manually in desktop "
        "spreadsheets consumes hours of recurring analyst effort every week and introduces silent formula errors that "
        "compromise executive trust. <b>InsightAI</b> was conceived to eliminate this friction by unifying automated "
        "spreadsheet hygiene, dynamic multi-dimensional KPI tracking, classical and gradient-boosted Machine Learning, "
        "grounded natural-language querying, and automated PDF boardroom reporting inside one browser-accessible workspace.",
        styles["Body"],
    ))

    story.append(Paragraph("1.2 Existing System &amp; Limitations", styles["SectionHeading"]))
    story.append(Paragraph(
        "Existing analytical workflows available to growing teams fall into three disjointed categories, each presenting "
        "operational barriers when fast, accurate business intelligence is needed without specialized infrastructure:",
        styles["Body"],
    ))
    for bullet in [
        "<b>Spreadsheet-Centric Manual Reporting:</b> Microsoft Excel and Google Sheets excel at ad-hoc tabular entry "
        "but struggle to enforce reproducible data cleaning rules across recurring uploads. Building rolling cohorts, "
        "RFM customer clusters, or multivariate anomaly detectors demands fragile macros or manual exports.",
        "<b>Enterprise BI Suites (PowerBI / Tableau):</b> Legacy self-service BI tools require paid per-seat licenses, "
        "proprietary connector configuration, explicit schema modeling prior to charting, and separate Python or R "
        "scripting bridges to execute XGBoost forecasting or K-Means clustering.",
        "<b>Ungrounded Consumer LLM Chatbots:</b> Uploading business spreadsheets to generic conversational AI interfaces "
        "introduces two critical hazards: privacy exposure of proprietary revenue records on third-party chat logs, and "
        "arithmetic hallucination whenever a language model estimates sums, growth deltas, or margins without executing "
        "exact Pandas aggregations.",
    ]:
        story.append(Paragraph("&bull; " + bullet, styles["Bullet"]))

    story.append(Paragraph("TABLE I. COMPARISON BETWEEN TRADITIONAL BI / SPREADSHEET WORKFLOWS AND INSIGHTAI", styles["TableLabel"]))
    story.append(make_table(COMPARISON_TABLE, [1.55 * inch, 1.55 * inch, 1.6 * inch, 1.7 * inch], styles))
    story.append(Spacer(1, 8))

    story.append(Paragraph("1.3 Problem Formulation &amp; Architectural Scope", styles["SectionHeading"]))
    story.append(Paragraph(
        "Modern business intelligence systems frequently suffer from severe analytical fragmentation: data ingestion tools "
        "operate separately from statistical modeling pipelines, dashboards lack predictive forward-looking metrics, and "
        "natural-language Q&amp;A assistants remain untrustworthy for financial decisions. Formally, this project "
        "investigates the design of a secure, multi-tenant web platform capable of ingesting heterogeneous sales CSV, XLS, "
        "and XLSX workbooks (up to 50 MB), deterministically sanitizing malformed columns without data-loss regressions, "
        "mapping arbitrary header conventions onto canonical analytical roles, executing sub-second ML inference on daily "
        "time series and customer aggregates, and delivering verifiable numerical explanations alongside publication-ready PDFs.",
        styles["Body"],
    ))
    story.append(Paragraph(
        "Within the operational scope of <b>InsightAI</b>, every authenticated user operates inside an isolated workspace "
        "enforced via JSON Web Token (JWT) credentials and relational foreign-key ownership checks. To guarantee instant "
        "evaluation for academic reviewers and prospective business analysts without requiring external dataset preparation, "
        "the platform also bundles a one-click synthetic enterprise workspace containing <b>1,503 transactional orders "
        "across 65 customers</b> totaling <b>$2.35M in revenue</b> and <b>$1.22M in net profit (52.09% margin)</b>, alongside "
        "dirty messy-CSV fixtures demonstrating automated duplicate removal and missing-value remediation.",
        styles["Body"],
    ))

    story.append(Paragraph("1.4 Proposed Solution &amp; End-to-End Pipeline", styles["SectionHeading"]))
    story.append(Paragraph(
        "<b>InsightAI</b> resolves these structural limitations through a cohesive five-stage automated decision-support "
        "pipeline combining deterministic Pandas preprocessing, Scikit-learn/XGBoost predictive modeling, strict "
        "aggregation-grounded conversational intelligence, and vector-crisp ReportLab PDF compilation:",
        styles["Body"],
    ))
    add_figure(
        story,
        ASSETS / "fig1_block_diagram.png",
        "Fig. 1. End-to-End System Flow Block Diagram of InsightAI",
        styles,
        width=6.45 * inch,
        height=3.55 * inch,
    )
    story.append(Paragraph(
        "As depicted in <b>Fig. 1</b>, Stage 1 validates incoming uploads by extension whitelist and byte-size ceiling before "
        "persisting immutable raw files through the storage abstraction layer. Stage 2 invokes <b>DataProcessor</b> to "
        "normalize headers to snake_case, strip currency punctuation, parse temporal strings, remove duplicate records, "
        "impute null numeric entries via column medians, and compute a weighted completeness score. Stage 3 feeds the "
        "cleaned dataset into <b>AnalyticsEngine</b> for real-time KPI filtering across date windows, categories, and "
        "geographic regions. Stage 4 executes predictive ML models—covering 7/30/90-day forecasting, five-tier K-Means "
        "RFM segmentation, and Isolation Forest anomaly detection. Finally, Stage 5 exposes interactive Recharts dashboards, "
        "the hallucination-free <b>Ask InsightAI</b> chat endpoint, and downloadable executive PDF briefings.",
        styles["Body"],
    ))

    story.append(Paragraph("1.5 Research &amp; Engineering Objectives", styles["SectionHeading"]))
    story.append(Paragraph(
        "The engineering lifecycle of InsightAI was governed by six measurable system objectives:",
        styles["Body"],
    ))
    for obj in [
        "<b>Objective 1 – Automated Spreadsheet Hygiene &amp; Semantic Role Mapping:</b> Design a deterministic ingestion "
        "pipeline capable of parsing heterogeneous CSV/Excel layouts, repairing missing values and duplicates, and "
        "mapping column headers to canonical roles (revenue, profit, date, customer, product, quantity, category, region) "
        "with user-editable overrides.",
        "<b>Objective 2 – Sub-Second Interactive Multi-Dimensional Analytics:</b> Engineer a filterable KPI engine computing "
        "Total Revenue, Units Sold, Total Profit, Order Count, Average Order Value (AOV), Active Customers, and period-over-period "
        "growth deltas alongside daily/monthly/yearly trend series.",
        "<b>Objective 3 – Predictive Forecasting, RFM Clustering &amp; Anomaly Detection:</b> Integrate XGBoost, Random Forest, "
        "Linear Regression, and Moving Average forecasters with 90% empirical confidence bands, K-Means RFM customer "
        "segmentation, and Isolation Forest + Z-score anomaly alerts.",
        "<b>Objective 4 – Hallucination-Free Conversational Business Intelligence:</b> Implement <b>Ask InsightAI</b> so every "
        "natural-language business query retrieves ground-truth Pandas aggregations before producing executive narratives "
        "and inline chart payloads.",
        "<b>Objective 5 – One-Click Executive PDF Briefing Generation:</b> Build an automated ReportLab and Matplotlib document "
        "pipeline exporting high-resolution trend figures, KPI tables, and strategic action items.",
        "<b>Objective 6 – Cloud-Native Production Deployment &amp; Automated QA:</b> Verify functional reliability with Pytest, "
        "Vitest, and TypeScript builds, containerize services with Docker Compose, and deploy cleanly across Vercel and Render.",
    ]:
        story.append(Paragraph("&bull; " + obj, styles["Bullet"]))

    story.append(Paragraph("1.6 Market Potential &amp; Competitive Positioning", styles["SectionHeading"]))
    story.append(Paragraph(
        "Global demand for accessible self-service analytics among e-commerce sellers, D2C consumer brands, regional retail "
        "chains, and software startups continues to outpace enterprise BI seat adoption. Teams generating between ten "
        "thousand and ten million dollars in annual revenue rarely possess budgets for Snowflake warehouses, dbt pipelines, "
        "or enterprise Tableau deployments, yet urgently require weekly demand forecasting and churn prevention. By "
        "unifying spreadsheet cleanup, predictive machine learning, and natural-language exploration under a zero-license "
        "open-source architecture deployable in minutes, InsightAI occupies a high-utility sweet spot between fragile "
        "manual spreadsheets and costly enterprise software.",
        styles["Body"],
    ))

    story.append(Paragraph("1.7 Innovativeness &amp; Grounded Intelligence Design", styles["SectionHeading"]))
    story.append(Paragraph(
        "Unlike thin generative AI wrappers that transmit raw CSV rows directly to external language models and risk fabrications "
        "or context-window truncation, InsightAI enforces an <b>Aggregation-First Grounding Architecture</b>. Every metric "
        "presented in Ask InsightAI—whether identifying the top-revenue item ($608,065.18 for Enterprise CRM Pro in the demo "
        "workspace) or ranking five RFM cohorts—is computed deterministically in memory by Pandas and Scikit-learn before "
        "natural-language formatting occurs. Coupled with semantic column role inference, client-side route lazy loading, "
        "and automatic Render backend cold-start warmup pings, the system delivers both statistical rigor and web agility.",
        styles["Body"],
    ))

    story.append(Paragraph("1.8 Target Persona Usefulness", styles["SectionHeading"]))
    for u in [
        "<b>Startup Founders &amp; Business Owners:</b> Instantly diagnose margin drivers, revenue seasonality, and customer "
        "concentration risks without writing SQL queries or spreadsheet pivot macros.",
        "<b>Marketing &amp; Growth Teams:</b> Target VIP and Loyal customer tiers for referral rewards while launching win-back "
        "retention campaigns toward At-Risk and Lost RFM segments identified automatically.",
        "<b>Operations &amp; Finance Analysts:</b> Detect anomalous revenue spikes or drops early, compare 30-day multi-model "
        "projections across conservative and non-linear estimators, and export boardroom PDF briefings in seconds.",
    ]:
        story.append(Paragraph("&bull; " + u, styles["Bullet"]))

    story.append(Paragraph("1.9 Organization of the Report", styles["SectionHeading"]))
    story.append(Paragraph(
        "The remainder of this thesis is organized systematically across five additional chapters and three supporting "
        "appendices. <b>Chapter 2 (Requirement Engineering)</b> examines technical, economic, and operational feasibility "
        "alongside hardware, software, functional, non-functional, and use-case specifications. <b>Chapter 3 (Analysis, "
        "Conceptual Design &amp; Technical Architecture)</b> details the four-tier backend architecture, React SPA structure, "
        "sequence workflows, class modules, Level 0/1 DFDs, E-R schema, and REST API contracts. <b>Chapter 4 (Implementation "
        "&amp; Testing)</b> documents the seven-phase engineering methodology, mathematical algorithms, DevOps deployment "
        "topology, and unit/integration test suites. <b>Chapter 5 (Results &amp; Discussion)</b> presents verified live UI "
        "snapshots, ML visual plots, quantitative latency/accuracy tables, and system insights. Finally, <b>Chapter 6</b> "
        "concludes the work and outlines future enhancements, followed by References and Appendices A–C.",
        styles["Body"],
    ))
