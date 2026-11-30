from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

ROOT = Path(__file__).resolve().parent
PPT_ASSETS = ROOT / "ppt_assets"
OUT_PPT = ROOT / "InsightAI_Presentation.pptx"

BG_PATH = PPT_ASSETS / "slide_bg_master.png"
ACROPOLIS_LOGO = PPT_ASSETS / "acropolis_logo_transparent.png"
IT_LOGO = PPT_ASSETS / "raw_2.png"

DARK_TITLE = RGBColor(38, 38, 38)
BODY_BLACK = RGBColor(18, 18, 18)
SUB_GRAY = RGBColor(89, 89, 89)
TOC_NUM_RED = RGBColor(165, 48, 16)
TOC_TEXT_GRAY = RGBColor(63, 63, 63)
RIBBON_RED = RGBColor(168, 45, 20)
THANK_GREEN = RGBColor(131, 153, 67)
QUERY_PEACH = RGBColor(249, 205, 194)
WHITE = RGBColor(255, 255, 255)


def add_master_chrome(slide, page_num: int | None):
    slide.shapes.add_picture(str(BG_PATH), Inches(0), Inches(0), width=Inches(13.333), height=Inches(7.5))
    slide.shapes.add_picture(str(ACROPOLIS_LOGO), Inches(0.18), Inches(0.06), width=Inches(1.62), height=Inches(1.38))
    slide.shapes.add_picture(str(IT_LOGO), Inches(12.12), Inches(0.06), width=Inches(1.06), height=Inches(1.20))

    if page_num is not None:
        # Brick-red bottom-right left-pointing arrow/pentagon matching template
        fb = slide.shapes.build_freeform(Inches(11.82), Inches(6.95))
        fb.add_line_segments([
            (Inches(13.333), Inches(6.95)),
            (Inches(13.333), Inches(7.42)),
            (Inches(11.82), Inches(7.42)),
            (Inches(11.58), Inches(7.185)),
            (Inches(11.82), Inches(6.95)),
        ], close=True)
        ribbon = fb.convert_to_shape()
        ribbon.fill.solid()
        ribbon.fill.fore_color.rgb = RIBBON_RED
        ribbon.line.fill.background()

        tb = slide.shapes.add_textbox(Inches(12.25), Inches(6.94), Inches(1.00), Inches(0.46))
        tf = tb.text_frame
        tf.word_wrap = False
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.RIGHT
        r = p.add_run()
        r.text = str(page_num)
        r.font.name = "Palatino Linotype"
        r.font.size = Pt(20)
        r.font.color.rgb = WHITE


def add_centered_heading(slide, title_text: str):
    tb = slide.shapes.add_textbox(Inches(2.3), Inches(0.68), Inches(8.8), Inches(0.92))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = title_text
    r.font.name = "Times New Roman"
    r.font.size = Pt(39)
    r.font.color.rgb = DARK_TITLE


def add_bullet_slide(prs, page_num: int, heading: str | None, items: list[tuple[str, str]],
                     bullet_char: str = "▪", space_after: int = 12, font_size: int = 16,
                     intro_line: str | None = None):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_master_chrome(slide, page_num)
    if heading:
        add_centered_heading(slide, heading)
        top_y = Inches(1.75)
    else:
        top_y = Inches(1.35)

    tb = slide.shapes.add_textbox(Inches(3.05), top_y, Inches(9.05), Inches(5.1))
    tf = tb.text_frame
    tf.word_wrap = True

    first_para = True
    if intro_line:
        p = tf.paragraphs[0]
        first_para = False
        p.space_after = Pt(10)
        r = p.add_run()
        r.text = intro_line
        r.font.name = "Times New Roman"
        r.font.size = Pt(17)
        r.font.color.rgb = TOC_TEXT_GRAY

    for lead, body in items:
        p = tf.paragraphs[0] if first_para else tf.add_paragraph()
        first_para = False
        p.space_after = Pt(space_after)
        p.line_spacing = 1.18

        if bullet_char:
            rb = p.add_run()
            rb.text = f"{bullet_char}  "
            rb.font.name = "Arial"
            rb.font.size = Pt(font_size)
            rb.font.color.rgb = BODY_BLACK

        if lead:
            rl = p.add_run()
            rl.text = lead + " "
            rl.font.name = "Times New Roman"
            rl.font.bold = True
            rl.font.size = Pt(font_size)
            rl.font.color.rgb = BODY_BLACK

        rbody = p.add_run()
        rbody.text = body
        rbody.font.name = "Times New Roman"
        rbody.font.size = Pt(font_size)
        rbody.font.color.rgb = BODY_BLACK
    return slide


def add_check_stack_slide(prs, page_num: int, heading: str | None, sections: list[tuple[str, list[str]]]):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_master_chrome(slide, page_num)
    if heading:
        add_centered_heading(slide, heading)
        top_y = Inches(1.78)
    else:
        top_y = Inches(1.30)

    tb = slide.shapes.add_textbox(Inches(3.05), top_y, Inches(9.0), Inches(5.1))
    tf = tb.text_frame
    tf.word_wrap = True
    first = True
    for sec_title, lines in sections:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.space_before = Pt(10)
        p.space_after = Pt(3)
        rt = p.add_run()
        rt.text = f"✓  {sec_title}"
        rt.font.name = "Times New Roman"
        rt.font.bold = True
        rt.font.size = Pt(16.5)
        rt.font.color.rgb = DARK_TITLE

        for ln in lines:
            pl = tf.add_paragraph()
            pl.space_after = Pt(3)
            rl = pl.add_run()
            rl.text = ln
            rl.font.name = "Times New Roman"
            rl.font.size = Pt(15.5)
            rl.font.color.rgb = TOC_TEXT_GRAY


def build_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # ==================== SLIDE 1: TITLE SLIDE ====================
    s1 = prs.slides.add_slide(blank)
    add_master_chrome(s1, None)

    tb_t = s1.shapes.add_textbox(Inches(2.3), Inches(1.85), Inches(9.6), Inches(1.9))
    tf_t = tb_t.text_frame
    tf_t.word_wrap = True
    p1 = tf_t.paragraphs[0]
    p1.alignment = PP_ALIGN.CENTER
    r1 = p1.add_run()
    r1.text = "InsightAI – AI-Powered\nBusiness Intelligence Platform"
    r1.font.name = "Century Gothic"
    r1.font.bold = True
    r1.font.italic = True
    r1.font.size = Pt(46)
    r1.font.color.rgb = DARK_TITLE

    tb_g = s1.shapes.add_textbox(Inches(2.68), Inches(4.35), Inches(3.8), Inches(2.3))
    tf_g = tb_g.text_frame
    tf_g.word_wrap = True
    guide_lines = [
        ("Guided By:", True, 6),
        ("  Internal Guide:", True, 2),
        ("  Prof. Ankita Agrawal", False, 10),
        ("  External Guide:", True, 2),
        ("  Mr. Naman Jagtap", False, 2),
    ]
    for i, (txt, is_b, sa) in enumerate(guide_lines):
        pg = tf_g.paragraphs[0] if i == 0 else tf_g.add_paragraph()
        pg.space_after = Pt(sa)
        rg = pg.add_run()
        rg.text = txt
        rg.font.name = "Times New Roman"
        rg.font.bold = is_b
        rg.font.size = Pt(14)
        rg.font.color.rgb = SUB_GRAY

    tb_s = s1.shapes.add_textbox(Inches(7.72), Inches(4.35), Inches(4.4), Inches(2.3))
    tf_s = tb_s.text_frame
    tf_s.word_wrap = True
    pres_lines = [
        ("Presented By:", True, 6),
        ("Arham Mehta (0827IT231031)", False, 4),
        ("Divyanshu Patil (0827IT231044)", False, 4),
        ("Hariom Patidar (0827IT231049)", False, 4),
        ("Hiral Shah (0827IT231056)", False, 4),
    ]
    for i, (txt, is_b, sa) in enumerate(pres_lines):
        ps = tf_s.paragraphs[0] if i == 0 else tf_s.add_paragraph()
        ps.space_after = Pt(sa)
        rs = ps.add_run()
        rs.text = txt
        rs.font.name = "Times New Roman"
        rs.font.bold = is_b
        rs.font.size = Pt(14)
        rs.font.color.rgb = SUB_GRAY

    # ==================== SLIDE 2: CONTENTS ====================
    s2 = prs.slides.add_slide(blank)
    add_master_chrome(s2, 2)
    add_centered_heading(s2, "Contents")
    tb_c = s2.shapes.add_textbox(Inches(2.8), Inches(1.55), Inches(7.2), Inches(5.3))
    tf_c = tb_c.text_frame
    toc_items = [
        "Abstract", "Introduction", "Problem Statement", "Proposed Solution",
        "Objectives", "System Architecture", "Technology Stack", "Domain Applications",
        "Testing & Performance", "Results & Advantages", "Conclusion & Future Scope",
    ]
    for idx, label in enumerate(toc_items, 1):
        pc = tf_c.paragraphs[0] if idx == 1 else tf_c.add_paragraph()
        pc.space_after = Pt(7)
        rn = pc.add_run()
        rn.text = f"{idx}.\t"
        rn.font.name = "Century Gothic"
        rn.font.size = Pt(17)
        rn.font.color.rgb = TOC_NUM_RED
        rl = pc.add_run()
        rl.text = label
        rl.font.name = "Times New Roman"
        rl.font.size = Pt(16.5)
        rl.font.color.rgb = TOC_TEXT_GRAY

    # ==================== SLIDE 3: 1. ABSTRACT ====================
    add_bullet_slide(
        prs, 3, "1. Abstract",
        [
            ("The Context:", "Small and mid-sized enterprises store sales data in fragmented CSV and Excel files but lack affordable tools for automated cleaning and predictive analytics."),
            ("The Innovation:", "InsightAI is a full-stack AI-powered Business Intelligence platform transforming raw spreadsheets into live KPIs, ML forecasts, RFM segments, and PDF briefings."),
            ("The Architecture:", "Engineered with a React 18 TypeScript SPA frontend and a high-concurrency Python FastAPI, PostgreSQL, Pandas, Scikit-learn, XGBoost, and ReportLab backend."),
            ("The Capability:", "Automates dirty-data remediation, predicts 7/30/90-day sales, clusters customers into 5 RFM cohorts, flags anomalies, and answers grounded Ask InsightAI queries."),
            ("The Impact:", "Delivers zero-hallucination decision intelligence at zero license cost, containerized with Docker and deployed live on Vercel and Render."),
        ],
    )

    # ==================== SLIDE 4: 2. INTRODUCTION ====================
    add_bullet_slide(
        prs, 4, "2. Introduction",
        [
            ("What it is:", "InsightAI is an end-to-end, multi-tenant web Business Intelligence and predictive analytics platform built for operational sales and revenue teams."),
            ("The Goal:", "Bridge the gap between messy transactional spreadsheets and executive decision-making without requiring dedicated data engineers or SQL coding."),
            ("How it Works:", "Users upload CSV/XLS/XLSX files (or launch a 1-click 1,503-row demo), auto-clean records, filter KPIs, run ML predictions, and export PDF reports."),
            ("The Technology:", "Built using React 18, TypeScript, Tailwind CSS, Recharts, FastAPI, SQLAlchemy 2.0, PostgreSQL 16, XGBoost, Scikit-learn, Celery, Redis, and ReportLab."),
            ("Key Achievement:", "Processes dirty spreadsheets in under 25 ms, eliminates LLM numeric hallucinations via Pandas grounding, and operates live in the cloud."),
        ],
    )

    # ==================== SLIDE 5: 3. PROBLEM STATEMENT ====================
    add_bullet_slide(
        prs, 5, "3. Problem Statement",
        [
            ("Manual Cleaning Bottleneck:", "Commercial CSV and Excel exports contain currency symbols, duplicate orders, mixed dates, and null values that require hours of repetitive manual cleanup."),
            ("High Cost of Legacy BI Tools:", "Enterprise suites like PowerBI and Tableau require paid per-seat licenses, complex setup, and external scripting bridges for ML forecasting or clustering."),
            ("LLM Numeric Hallucination Risk:", "Pasting confidential sales spreadsheets into generic AI chatbots risks corporate data exposure and fabricated totals without deterministic Pandas verification."),
            ("Fragmented Analytical Workflow:", "Data hygiene, interactive dashboards, customer RFM segmentation, anomaly surveillance, and PDF boardroom reporting remain disconnected across separate tools."),
        ],
        space_after=16,
    )

    # ==================== SLIDE 6: 4. PROPOSED SOLUTION ====================
    add_bullet_slide(
        prs, 6, "4. Proposed Solution",
        [
            ("InsightAI Platform:", "An integrated, browser-accessible SaaS decision intelligence workspace isolating each user via salted bcrypt hashing and HS256 JWT authentication."),
            ("Automated Cleaner & Role Inference:", "Sanitizes currency formatting, drops duplicates, imputes nulls, scores data completeness, and maps 9 business roles with manual UI overrides."),
            ("Predictive ML Engine:", "Provides selectable XGBoost, Random Forest, Linear Regression, and Moving Average forecasts, 5-tier K-Means RFM cohorts, and Isolation Forest alerts."),
            ("Grounded Ask InsightAI:", "Pre-computes Pandas aggregations via compute_grounded_context() before generating natural-language answers and inline charts—eliminating hallucinations."),
            ("One-Click PDF & Cloud Access:", "Compiles Matplotlib charts and KPI summaries via ReportLab and runs live on Vercel (frontend) and Render (backend) with automatic health warmup."),
        ],
    )

    # ==================== SLIDE 7: 5. OBJECTIVES ====================
    add_bullet_slide(
        prs, 7, "5. Objectives",
        [
            ("Automated Spreadsheet Hygiene:", "Validate CSV/XLS/XLSX files up to 50 MB, remove duplicate records, impute missing numeric values, and map business column roles automatically."),
            ("Interactive Multi-Dimensional KPIs:", "Compute 6 live KPIs (Revenue, Units, Profit, Orders, AOV, Customers) filterable by date window, category, and region in under 100 ms."),
            ("Predictive ML Suite:", "Deliver 7/30/90-day revenue forecasts with 90% confidence intervals, K-Means RFM customer clustering, and Isolation Forest + Z-score anomaly alerts."),
            ("Zero-Hallucination Q&A & PDFs:", "Guarantee verified financial numbers inside Ask InsightAI conversations and export publication-grade ReportLab executive briefings."),
            ("Cloud Deployment & Quality Assurance:", "Containerize services via Docker Compose, validate reliability with Pytest and Vitest suites, and host live via Vercel and Render."),
        ],
        bullet_char="",
    )

    # ==================== SLIDE 8: 6. SYSTEM ARCHITECTURE ====================
    add_bullet_slide(
        prs, 8, "6. System Architecture",
        [
            ("Four-Tier Modular Design:", "Decouples presentation state, ASGI HTTP routing, statistical ML execution, and persistent storage for clean maintainability and cloud scalability."),
            ("Tier 1 – Presentation Layer (Frontend):", "React 18 + TypeScript SPA styled with Obsidian-Violet Tailwind CSS, Recharts canvases, React.lazy() route splitting, and useBackendWarmup pings."),
            ("Tier 2 – ASGI Gateway & Security:", "FastAPI 0.115 validates Pydantic v2 payloads, enforces CORS allowlists, and verifies HS256 JWT Bearer ownership on 22 REST routes."),
            ("Tier 3 – Analytics & ML Compute:", "DataProcessor, AnalyticsEngine, Scikit-learn/XGBoost pipelines, grounded Ask InsightAI service, and ReportLab/Matplotlib PDF generator."),
            ("Tier 4 – Persistence & Async Queue:", "PostgreSQL 16 (with SQLite dev fallback), SQLAlchemy 2.0 ORM (5 normalized tables), local/S3 file storage, and Celery 5.4 + Redis 7 workers."),
        ],
    )

    # ==================== SLIDE 9: 7. TECHNOLOGY STACK (PART 1) ====================
    add_check_stack_slide(
        prs, 9, "7. Technology Stack",
        [
            ("Presentation Layer (Frontend UI/UX):", [
                "React 18 & TypeScript (Modular SPA with React.lazy() Code-Splitting)",
                "Tailwind CSS (Obsidian-Violet Dark Theme + Light Toggle) & Recharts",
            ]),
            ("Backend & REST API Layer:", [
                "Python 3.12+, FastAPI 0.115 (ASGI), Pydantic v2 & Uvicorn",
                "Passlib Bcrypt Password Hashing & HS256 JWT Authentication",
            ]),
            ("Database & Async Infrastructure:", [
                "PostgreSQL 16 (SQLite Local Fallback) with SQLAlchemy 2.0 ORM",
                "Redis 7 & Celery 5.4 Asynchronous Task Queue",
            ]),
            ("Data Science, ML & Reporting:", [
                "Pandas 2.2, NumPy 2.2, Scikit-learn 1.6, XGBoost 2.1, SciPy",
                "Matplotlib 3.10 & ReportLab 4.2 (Automated Executive PDF Export)",
            ]),
        ],
    )

    # ==================== SLIDE 10: 7. TECHNOLOGY STACK (PART 2) ====================
    add_check_stack_slide(
        prs, 10, None,
        [
            ("Quality Assurance & Static Analysis:", [
                "Pytest 8.3 (Backend Unit & Pipeline Tests – 7/7 Passed)",
                "Vitest 2.1 (Frontend Error Utility Tests – 4/4 Passed) & Ruff / TypeScript",
            ]),
            ("Version Control & Collaboration:", [
                "Git & GitHub (Team Co-Authored Commits: Arham, Divyanshu, Hariom, Hiral)",
            ]),
            ("Containerization & Cloud Hosting:", [
                "Docker & Docker Compose (Multi-Service Orchestration)",
                "Vercel Edge CDN (Frontend SPA) & Render Cloud Web Service (Docker Backend)",
            ]),
            ("Development & API Tooling:", [
                "Visual Studio Code, OpenAPI 3.1 / Swagger UI (/docs), GitHub Actions CI",
            ]),
        ],
    )

    # ==================== SLIDE 11: 8. DOMAIN APPLICATIONS ====================
    s11 = prs.slides.add_slide(blank)
    add_master_chrome(s11, 11)
    add_centered_heading(s11, "8. Domain Applications")
    tb11 = s11.shapes.add_textbox(Inches(3.0), Inches(1.75), Inches(9.0), Inches(5.0))
    tf11 = tb11.text_frame
    tf11.word_wrap = True
    p0 = tf11.paragraphs[0]
    p0.space_after = Pt(10)
    r0 = p0.add_run()
    r0.text = "InsightAI empowers data-driven decisions across multiple business domains:"
    r0.font.name = "Times New Roman"
    r0.font.size = Pt(17)
    r0.font.color.rgb = TOC_TEXT_GRAY

    apps = [
        ("i", "E-Commerce & D2C Brands:", "Automate messy order sheet hygiene, track AOV and category margins, identify high-spend VIP cohorts, and forecast peak seasonal demand."),
        ("ii", "SaaS & Subscription Startups:", "Monitor recurring revenue growth trajectories, detect unexpected daily billing anomalies via Isolation Forest, and trigger win-back campaigns for At-Risk accounts."),
        ("iii", "Retail Chains & Regional Distributors:", "Compare multi-region territory performance with instant category filters and generate executive boardroom PDF briefings without SQL teams."),
        ("iv", "Operations & Financial Analysts:", "Ask plain-English portfolio questions in Ask InsightAI backed by verified Pandas figures and compare 4 predictive models side by side."),
    ]
    for roman, title, desc in apps:
        pa = tf11.add_paragraph()
        pa.space_after = Pt(12)
        pa.line_spacing = 1.18
        rr = pa.add_run()
        rr.text = f"{roman}   "
        rr.font.name = "Century Gothic"
        rr.font.size = Pt(16)
        rr.font.color.rgb = TOC_NUM_RED
        rt = pa.add_run()
        rt.text = title + " "
        rt.font.name = "Times New Roman"
        rt.font.bold = True
        rt.font.size = Pt(16)
        rt.font.color.rgb = BODY_BLACK
        rd = pa.add_run()
        rd.text = desc
        rd.font.name = "Times New Roman"
        rd.font.size = Pt(16)
        rd.font.color.rgb = BODY_BLACK

    # ==================== SLIDE 12: 9. TESTING & PERFORMANCE ====================
    add_bullet_slide(
        prs, 12, "9. Testing & Performance",
        [
            ("Unit Testing (7/7 Pytest, 4/4 Vitest):", "Validated duplicate pruning, currency parsing, role mapping heuristics, AnalyticsEngine KPIs, ML safety guards, and frontend Axios error handlers."),
            ("Integration & Cloud Probe Checks:", "Verified Vercel SPA (HTTP 200), Render /health & /docs (HTTP 200), JWT HTTP 401/403 tenant isolation, and full demo-to-PDF E2E workflows."),
            ("Measured Cleaning & KPI Latency:", "1,503-row demo CSV processed in 23.8 ms (100% quality); 225-row messy CSV remediated in 11.7 ms (99.11% quality); KPI overview in 65.0 ms."),
            ("ML Inference & Warmup Performance:", "Forecasting & K-Means RFM execute in 19–506 ms; React.lazy() splitting and /health warmup pings minimize Vercel-to-Render cold start latency."),
            ("Static Verification:", "Passed strict TypeScript compilation (tsc && vite build) and Ruff Python lint checks with zero warnings prior to cloud release."),
        ],
        bullet_char="✓",
        space_after=10,
    )

    # ==================== SLIDE 13: 10. RESULTS & ADVANTAGES ====================
    add_bullet_slide(
        prs, 13, "10. Results & Advantages",
        [
            ("Verified Demo Workspace ($2.35M):", "Processes 1,503 orders across 65 customers accurately—surfacing $1.22M profit (52.09% margin), 6,331 units, and $1,562.19 AOV."),
            ("Multi-Model Forecast Accuracy:", "180-day evaluation enables direct model comparison: Random Forest achieved lowest MAE ($5,315.46) while Linear Regression hit 35.85% MAPE."),
            ("Actionable RFM Pareto Insights:", "K-Means clustering revealed 10 VIP accounts (15.38%) generate $1,027,884.95 (43.78% of revenue) while flagging 18 At-Risk accounts for win-back."),
            ("Zero-Hallucination Chat & Instant PDF:", "Ask InsightAI answered top-product queries accurately ($608,065.18 for Enterprise CRM Pro in 494.6 ms); ReportLab exports crisp executive PDFs."),
            ("Zero License Cost & Accessible UX:", "Replaces costly BI subscriptions with instant 1-Click Demo exploration and zero-setup browser analytics."),
        ],
        intro_line="The deployed system successfully delivers:",
    )

    # ==================== SLIDE 14: 11. CONCLUSION & FUTURE SCOPE ====================
    s14 = prs.slides.add_slide(blank)
    add_master_chrome(s14, 14)
    add_centered_heading(s14, "11. Conclusion & Future Scope")
    tb14 = s14.shapes.add_textbox(Inches(2.9), Inches(1.78), Inches(9.1), Inches(5.0))
    tf14 = tb14.text_frame
    tf14.word_wrap = True

    for i, (heading_lbl, body_txt) in enumerate([
        ("Conclusion:",
         "InsightAI unifies automated spreadsheet hygiene, real-time interactive KPI exploration, selectable XGBoost/RF/Linear/MA forecasting, K-Means RFM segmentation, Isolation Forest anomaly alerts, grounded Ask InsightAI Q&A, and ReportLab PDF export in a secure, zero-license cloud platform verified by automated tests and live deployment."),
        ("Future Scope:",
         "Upcoming roadmap milestones include native OAuth connectors for Shopify, Stripe, WooCommerce, and Google Sheets; scheduled weekly Celery Beat executive PDF email/Slack digests; Prophet multi-seasonality regressors with promotional event flags; and organization-level multi-team RBAC audit logs."),
    ]):
        ph = tf14.paragraphs[0] if i == 0 else tf14.add_paragraph()
        ph.space_before = Pt(6 if i > 0 else 0)
        ph.space_after = Pt(6)
        rh = ph.add_run()
        rh.text = heading_lbl
        rh.font.name = "Times New Roman"
        rh.font.bold = True
        rh.font.size = Pt(17)
        rh.font.color.rgb = DARK_TITLE

        pb = tf14.add_paragraph()
        pb.space_after = Pt(14)
        pb.line_spacing = 1.22
        pb.left_indent = Inches(0.35)
        rb = pb.add_run()
        rb.text = body_txt
        rb.font.name = "Times New Roman"
        rb.font.size = Pt(16)
        rb.font.color.rgb = TOC_TEXT_GRAY

    # ==================== SLIDE 15: GITHUB & LIVE DEPLOYMENT LINKS ====================
    s15 = prs.slides.add_slide(blank)
    add_master_chrome(s15, 15)
    tb15 = s15.shapes.add_textbox(Inches(2.9), Inches(1.15), Inches(9.2), Inches(4.5))
    tf15 = tb15.text_frame
    tf15.word_wrap = True

    p15 = tf15.paragraphs[0]
    p15.space_after = Pt(22)
    r15 = p15.add_run()
    r15.text = "GitHub & Live Deployment Links -"
    r15.font.name = "Times New Roman"
    r15.font.size = Pt(34)
    r15.font.color.rgb = DARK_TITLE

    links = [
        ("GitHub Repository:", "https://github.com/hiral1609/InsightAI"),
        ("Live Web App (Vercel):", "https://insight-ai-opal-five.vercel.app"),
        ("Live API Docs (Render):", "https://insightai-backend-xcbq.onrender.com/docs"),
    ]
    for lbl, url in links:
        pl = tf15.add_paragraph()
        pl.space_after = Pt(16)
        pl.left_indent = Inches(0.35)
        r_lbl = pl.add_run()
        r_lbl.text = lbl + "\n"
        r_lbl.font.name = "Times New Roman"
        r_lbl.font.bold = True
        r_lbl.font.size = Pt(17)
        r_lbl.font.color.rgb = TOC_NUM_RED
        r_url = pl.add_run()
        r_url.text = url
        r_url.font.name = "Times New Roman"
        r_url.font.size = Pt(18)
        r_url.font.color.rgb = TOC_TEXT_GRAY

    # ==================== SLIDE 16: REFERENCES ====================
    add_bullet_slide(
        prs, 16, "REFERENCES",
        [
            ("", "S. Ramírez, \"FastAPI: Modern, high-performance Python web framework for building APIs.\" [Online]. Available: https://fastapi.tiangolo.com"),
            ("", "T. Chen and C. Guestrin, \"XGBoost: A Scalable Tree Boosting System,\" in Proc. 22nd ACM SIGKDD Int. Conf. Knowledge Discovery & Data Mining, pp. 785–794."),
            ("", "F. Pedregosa et al., \"Scikit-learn: Machine Learning in Python,\" Journal of Machine Learning Research (JMLR), vol. 12, pp. 2825–2830."),
            ("", "F. T. Liu, K. M. Ting, and Z.-H. Zhou, \"Isolation Forest,\" in Proc. 8th IEEE Int. Conf. Data Mining (ICDM), pp. 413–422."),
            ("", "React 18, Pandas, SQLAlchemy 2.0 & ReportLab Official Documentation. [Online]. Available: react.dev | pandas.pydata.org | docs.reportlab.com"),
        ],
        space_after=14,
        font_size=15,
    )

    # ==================== SLIDE 17: THANK YOU ====================
    s17 = prs.slides.add_slide(blank)
    add_master_chrome(s17, 17)
    tb17 = s17.shapes.add_textbox(Inches(3.2), Inches(2.0), Inches(7.2), Inches(3.6))
    tf17 = tb17.text_frame
    tf17.word_wrap = True

    pt1 = tf17.paragraphs[0]
    pt1.alignment = PP_ALIGN.CENTER
    pt1.space_after = Pt(14)
    rt1 = pt1.add_run()
    rt1.text = "~Thank You"
    rt1.font.name = "Palatino Linotype"
    rt1.font.bold = True
    rt1.font.size = Pt(54)
    rt1.font.color.rgb = THANK_GREEN

    for word in ["Any", "Queries"]:
        pq = tf17.add_paragraph()
        pq.alignment = PP_ALIGN.CENTER
        pq.space_after = Pt(8)
        rq = pq.add_run()
        rq.text = word
        rq.font.name = "Palatino Linotype"
        rq.font.bold = True
        rq.font.size = Pt(52)
        rq.font.color.rgb = QUERY_PEACH

    prs.save(str(OUT_PPT))
    print("Generated PPTX:", OUT_PPT, "| Total slides:", len(prs.slides))


if __name__ == "__main__":
    build_deck()
