from pathlib import Path
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "report_assets"
SHOTS = ROOT / "screenshots"
PPT_ASSETS = ROOT / "ppt_assets"
OUT_PPT = ROOT / "InsightAI_Showcase_Deck.pptx"

BG_DARK = PPT_ASSETS / "showcase_bg_dark.png"
BG_LIGHT = PPT_ASSETS / "showcase_bg_light.png"
ACROPOLIS_LOGO = PPT_ASSETS / "acropolis_logo_transparent.png"
IT_LOGO = PPT_ASSETS / "raw_2.png"

C_DARK_CARD = RGBColor(21, 17, 50)
C_DARK_CARD2 = RGBColor(28, 22, 66)
C_LIGHT_CARD = RGBColor(255, 255, 255)
C_WHITE = RGBColor(255, 255, 255)
C_INK = RGBColor(15, 23, 42)
C_MUTED_LIGHT = RGBColor(203, 213, 225)
C_MUTED_DARK = RGBColor(71, 85, 105)

C_VIOLET = RGBColor(139, 92, 246)
C_PURPLE = RGBColor(124, 58, 237)
C_INDIGO = RGBColor(79, 70, 229)
C_CYAN = RGBColor(6, 182, 212)
C_SKY = RGBColor(56, 189, 248)
C_EMERALD = RGBColor(16, 185, 129)
C_AMBER = RGBColor(245, 158, 11)
C_ROSE = RGBColor(244, 63, 94)
C_CORAL = RGBColor(251, 146, 120)


def add_rounded_card(slide, x, y, w, h, fill_rgb, border_rgb=None, border_pt=1.5, radius=0.06):
    sh = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.adjustments[0] = radius
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill_rgb
    if border_rgb:
        sh.line.color.rgb = border_rgb
        sh.line.width = Pt(border_pt)
    else:
        sh.line.fill.background()
    sh.shadow.inherit = False
    return sh


def add_pill(slide, x, y, w, h, text, fill_rgb, text_rgb=C_WHITE, font_pt=10.5, bold=True):
    sh = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.adjustments[0] = 0.5
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill_rgb
    sh.line.fill.background()
    tf = sh.text_frame
    tf.word_wrap = False
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = text
    r.font.name = "Segoe UI"
    r.font.bold = bold
    r.font.size = Pt(font_pt)
    r.font.color.rgb = text_rgb
    return sh


def add_fit_picture(slide, img_path: Path, x, y, max_w, max_h):
    with Image.open(img_path) as im:
        iw, ih = im.size
    ratio = min(max_w / iw, max_h / ih)
    pw = iw * ratio
    ph = ih * ratio
    px = x + (max_w - pw) / 2
    py = y + (max_h - ph) / 2
    return slide.shapes.add_picture(str(img_path), Inches(px), Inches(py), width=Inches(pw), height=Inches(ph))


def add_text(slide, x, y, w, h, text, size=14, color=C_WHITE, bold=False, italic=False,
             align=PP_ALIGN.LEFT, font="Segoe UI", anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Pt(2)
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = text
    r.font.name = font
    r.font.bold = bold
    r.font.italic = italic
    r.font.size = Pt(size)
    r.font.color.rgb = color
    return tb


def add_logos(slide):
    add_rounded_card(slide, 0.42, 0.26, 1.34, 0.92, C_WHITE, border_rgb=RGBColor(226, 232, 240), border_pt=1.0, radius=0.16)
    add_fit_picture(slide, ACROPOLIS_LOGO, 0.49, 0.30, 1.20, 0.84)
    add_rounded_card(slide, 11.86, 0.26, 1.05, 0.92, C_WHITE, border_rgb=RGBColor(226, 232, 240), border_pt=1.0, radius=0.16)
    add_fit_picture(slide, IT_LOGO, 11.98, 0.31, 0.81, 0.82)


def add_chrome(slide, dark: bool, title: str | None, page_num: int, accent=C_VIOLET):
    slide.shapes.add_picture(str(BG_DARK if dark else BG_LIGHT), Inches(0), Inches(0), width=Inches(13.333), height=Inches(7.5))
    add_logos(slide)

    if title:
        add_pill(slide, 5.42, 0.26, 2.50, 0.26, "INSIGHTAI  •  MAJOR PROJECT", accent, C_WHITE, font_pt=8.5)
        add_text(slide, 2.05, 0.56, 9.25, 0.65, title, size=30, bold=True,
                 color=C_WHITE if dark else C_INK, align=PP_ALIGN.CENTER)

    foot_col = RGBColor(148, 163, 184) if dark else RGBColor(100, 116, 139)
    add_text(slide, 0.48, 7.08, 10.5, 0.28,
             "InsightAI – AI-Powered Business Intelligence Platform   |   Acropolis Institute of Technology & Research, Indore",
             size=9.5, color=foot_col)
    add_pill(slide, 12.22, 7.03, 0.68, 0.30, str(page_num), accent, C_WHITE, font_pt=11)


def add_colorful_cards(prs, dark: bool, page_num: int, title: str | None, accent,
                       cards_data: list[tuple[str, str, RGBColor]], intro: str | None = None,
                       top_offset: float = 1.48):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, dark, title, page_num, accent)

    y_start = top_offset
    if intro:
        add_text(slide, 0.85, y_start - 0.12, 11.6, 0.35, intro, size=14, bold=True,
                 color=C_SKY if dark else C_INDIGO, align=PP_ALIGN.CENTER)
        y_start += 0.34

    n = len(cards_data)
    avail_h = 6.82 - y_start
    gap = 0.14
    card_h = (avail_h - gap * (n - 1)) / n

    card_bg = C_DARK_CARD if dark else C_LIGHT_CARD
    title_col = C_WHITE if dark else C_INK
    body_col = C_MUTED_LIGHT if dark else C_MUTED_DARK

    for i, (lead, body, col) in enumerate(cards_data):
        cy = y_start + i * (card_h + gap)
        add_rounded_card(slide, 0.85, cy, 11.63, card_h, card_bg, border_rgb=col, border_pt=1.6, radius=0.14)
        add_rounded_card(slide, 0.85, cy, 0.15, card_h, col, radius=0.04)
        if lead:
            add_pill(slide, 1.18, cy + (card_h - 0.36) / 2, 2.75, 0.36, lead, col, C_WHITE, font_pt=10.5)
            add_text(slide, 4.12, cy + 0.08, 8.15, card_h - 0.16, body, size=13.5, color=body_col,
                     anchor=MSO_ANCHOR.MIDDLE)
        else:
            add_text(slide, 1.22, cy + 0.08, 11.05, card_h - 0.16, body, size=13.5, color=title_col,
                     anchor=MSO_ANCHOR.MIDDLE)
    return slide


def build_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # ==================== SLIDE 1: CLEAN COLORFUL TITLE SLIDE ====================
    # Strictly Project Name + Guided By (Internal/External) + Presented By (4 names)
    s1 = prs.slides.add_slide(blank)
    s1.shapes.add_picture(str(BG_DARK), Inches(0), Inches(0), width=Inches(13.333), height=Inches(7.5))
    add_logos(s1)

    add_pill(s1, 4.72, 0.55, 3.88, 0.32, "DEPARTMENT OF INFORMATION TECHNOLOGY", C_PURPLE, C_WHITE, font_pt=9.5)
    add_text(s1, 1.2, 1.45, 10.93, 1.85,
             "InsightAI – AI-Powered\nBusiness Intelligence Platform",
             size=44, bold=True, italic=True, color=C_WHITE, align=PP_ALIGN.CENTER, font="Century Gothic")

    # Accent underline glow bar
    add_rounded_card(s1, 5.16, 3.40, 3.0, 0.08, C_CYAN, radius=0.5)

    # Guided By Card (Left)
    add_rounded_card(s1, 1.35, 3.95, 4.95, 2.65, C_DARK_CARD, border_rgb=C_EMERALD, border_pt=1.8, radius=0.08)
    add_pill(s1, 1.65, 4.18, 1.75, 0.32, "GUIDED BY", C_EMERALD, C_WHITE, font_pt=10)
    add_text(s1, 1.65, 4.65, 4.35, 1.75,
             "Internal Guide:\n  Prof. Ankita Agrawal\n\nExternal Guide:\n  Mr. Naman Jagtap",
             size=14, bold=True, color=C_WHITE)

    # Presented By Card (Right)
    add_rounded_card(s1, 7.03, 3.95, 4.95, 2.65, C_DARK_CARD, border_rgb=C_VIOLET, border_pt=1.8, radius=0.08)
    add_pill(s1, 7.33, 4.18, 1.95, 0.32, "PRESENTED BY", C_VIOLET, C_WHITE, font_pt=10)
    team = [
        "Arham Mehta (0827IT231031)",
        "Divyanshu Patil (0827IT231044)",
        "Hariom Patidar (0827IT231049)",
        "Hiral Shah (0827IT231056)",
    ]
    for i, nm in enumerate(team):
        ry = 4.66 + i * 0.45
        add_pill(s1, 7.33, ry + 0.03, 0.26, 0.26, str(i + 1), C_CYAN, C_INK, font_pt=9.5)
        add_text(s1, 7.72, ry - 0.01, 4.10, 0.34, nm, size=13.5, bold=True, color=C_WHITE)

    # ==================== SLIDE 2: CONTENTS (LIGHT COLORFUL GRID) ====================
    s2 = prs.slides.add_slide(blank)
    add_chrome(s2, False, "Contents", 2, C_INDIGO)
    toc = [
        ("01", "Abstract", C_PURPLE),
        ("02", "Introduction", C_INDIGO),
        ("03", "Problem Statement", C_ROSE),
        ("04", "Proposed Solution", C_EMERALD),
        ("05", "Objectives", C_CYAN),
        ("06", "System Architecture", C_VIOLET),
        ("07", "Technology Stack", C_INDIGO),
        ("08", "Domain Applications", C_AMBER),
        ("09", "Testing & Performance", C_EMERALD),
        ("10", "Results & Advantages", C_CYAN),
        ("11", "Conclusion & Future Scope", C_PURPLE),
    ]
    for i, (num, lbl, col) in enumerate(toc):
        col_i = 0 if i < 6 else 1
        row_i = i if i < 6 else (i - 6)
        cx = 1.05 + col_i * 5.75
        cy = 1.48 + row_i * 0.88
        add_rounded_card(s2, cx, cy, 5.45, 0.72, C_LIGHT_CARD, border_rgb=col, border_pt=1.5, radius=0.14)
        add_pill(s2, cx + 0.16, cy + 0.16, 0.56, 0.40, num, col, C_WHITE, font_pt=12)
        add_text(s2, cx + 0.88, cy + 0.12, 4.35, 0.48, lbl, size=15.5, bold=True, color=C_INK, anchor=MSO_ANCHOR.MIDDLE)

    # ==================== SLIDE 3: 1. ABSTRACT (DARK) ====================
    add_colorful_cards(
        prs, True, 3, "1. Abstract", C_PURPLE,
        [
            ("The Context", "Small and mid-sized enterprises store sales data in fragmented CSV and Excel sheets yet lack accessible tools for cleaning and forecasting.", C_VIOLET),
            ("The Innovation", "InsightAI is an AI-powered web BI platform converting raw spreadsheets into live KPIs, ML revenue forecasts, RFM segments, and PDFs.", C_CYAN),
            ("The Architecture", "Built on a React 18 TypeScript SPA frontend paired with a FastAPI, SQLAlchemy 2.0, PostgreSQL, XGBoost, Scikit-learn & ReportLab backend.", C_INDIGO),
            ("The Capability", "Cleans dirty records automatically, predicts 7/30/90-day revenue, clusters 5 RFM buyer tiers, flags anomalies, and powers grounded Ask InsightAI.", C_EMERALD),
            ("The Impact", "Eliminates numeric LLM hallucinations and costly per-seat BI fees through containerized Docker deployment live on Vercel & Render.", C_AMBER),
        ],
    )

    # ==================== SLIDE 4: 2. INTRODUCTION (LIGHT) ====================
    add_colorful_cards(
        prs, False, 4, "2. Introduction", C_INDIGO,
        [
            ("What It Is", "An end-to-end, multi-tenant Business Intelligence and predictive analytics SaaS web platform tailored for modern business teams.", C_PURPLE),
            ("The Goal", "Bridge the gap between messy transactional spreadsheets and executive decision-making without dedicated data engineers or SQL coding.", C_INDIGO),
            ("How It Works", "Upload CSV/XLS/XLSX files (or click the 1,503-row demo), auto-clean columns, slice interactive KPIs, run ML models, and export PDFs.", C_CYAN),
            ("The Technology", "Unified React 18, Tailwind CSS, Recharts, FastAPI, PostgreSQL 16, Pandas, XGBoost, K-Means, Isolation Forest, Celery & ReportLab stack.", C_EMERALD),
            ("Key Achievement", "Sanitizes messy spreadsheets in under 25 ms, eliminates chatbot hallucinations via Pandas grounding, and runs live in cloud production.", C_AMBER),
        ],
    )

    # ==================== SLIDE 5: 3. PROBLEM STATEMENT (DARK) ====================
    add_colorful_cards(
        prs, True, 5, "3. Problem Statement", C_ROSE,
        [
            ("Manual Cleaning Bottleneck", "Raw exports carry currency characters, duplicate orders, mixed dates, and missing values that consume hours of manual cleanup weekly.", C_ROSE),
            ("High Cost of Legacy BI", "PowerBI and Tableau demand paid per-seat licenses, manual schema setup, and external Python scripts for forecasting or clustering.", C_AMBER),
            ("Numeric Hallucination Risk", "Uploading proprietary sales sheets to generic AI chatbots exposes private ledgers and risks invented arithmetic totals.", C_VIOLET),
            ("Fragmented Tools", "Data hygiene, KPI dashboards, customer segmentation, anomaly detection, and boardroom PDF export stay isolated across separate tools.", C_CYAN),
        ],
    )

    # ==================== SLIDE 6: 4. PROPOSED SOLUTION (LIGHT) ====================
    add_colorful_cards(
        prs, False, 6, "4. Proposed Solution", C_EMERALD,
        [
            ("InsightAI Workspace", "Multi-tenant SaaS platform isolating each user's datasets securely via salted Passlib bcrypt hashing and signed HS256 JWT tokens.", C_PURPLE),
            ("Auto-Cleaner & Role Mapper", "Removes duplicates, parses currencies/dates, imputes nulls (99.11% score in 11.7 ms), and infers 9 business column roles automatically.", C_EMERALD),
            ("4-Model ML Forecasting & RFM", "Provides XGBoost, Random Forest, Linear Regression & MA predictions, 5-tier K-Means RFM cohorts, and Isolation Forest anomaly alerts.", C_CYAN),
            ("Zero-Hallucination Ask InsightAI", "Pre-computes Pandas summaries via compute_grounded_context() prior to generating cited answers and inline chart payloads.", C_INDIGO),
            ("1-Click PDF & Cloud Access", "Exports ReportLab + Matplotlib briefings and serves a pre-loaded $2.35M demo workspace live across Vercel and Render.", C_AMBER),
        ],
    )

    # ==================== SLIDE 7: 5. OBJECTIVES (DARK) ====================
    add_colorful_cards(
        prs, True, 7, "5. Objectives", C_CYAN,
        [
            ("01  •  Spreadsheet Hygiene", "Automatically validate CSV/XLS/XLSX files up to 50 MB, remove duplicate records, impute nulls, and infer semantic column roles.", C_PURPLE),
            ("02  •  Interactive KPIs", "Compute 6 dynamic KPIs (Revenue, Units, Profit, Orders, AOV, Customers) filterable by date window, category & region in <100 ms.", C_INDIGO),
            ("03  •  Predictive ML Suite", "Deliver 7/30/90-day forecasts with 90% prediction intervals, 5-tier K-Means RFM clustering, and Isolation Forest surveillance.", C_CYAN),
            ("04  •  Grounded Chat & PDFs", "Ensure hallucination-free conversational answers strictly tied to Pandas computations alongside 1-click ReportLab PDF reports.", C_EMERALD),
            ("05  •  Cloud & Automated QA", "Verify quality via Pytest & Vitest, containerize cleanly with Docker Compose, and maintain live production uptime on Vercel & Render.", C_AMBER),
        ],
    )

    # ==================== SLIDE 8: 6. SYSTEM ARCHITECTURE (LIGHT + DIAGRAM) ====================
    s8 = prs.slides.add_slide(blank)
    add_chrome(s8, False, "6. System Architecture", 8, C_VIOLET)
    add_rounded_card(s8, 0.55, 1.38, 7.35, 5.45, C_LIGHT_CARD, border_rgb=C_VIOLET, border_pt=1.8, radius=0.04)
    add_fit_picture(s8, ASSETS / "fig3_architecture.png", 0.68, 1.50, 7.09, 5.20)

    arch_tiers = [
        ("Presentation Layer", "React 18 SPA, TypeScript, Tailwind CSS, Recharts, React.lazy() code-splitting & /health warmup.", C_PURPLE),
        ("ASGI Gateway & Auth", "FastAPI 0.115, Pydantic v2, CORS whitelist, and HS256 JWT tenant guards across 22 routes.", C_INDIGO),
        ("Analytics & ML Engine", "DataProcessor, AnalyticsEngine, XGBoost/RF, K-Means RFM, Isolation Forest, Ask AI & ReportLab.", C_CYAN),
        ("Persistence & Async", "PostgreSQL 16 (SQLite fallback), SQLAlchemy 2.0 ORM, Local/S3 storage, Celery & Redis workers.", C_EMERALD),
    ]
    for i, (ah, ab, col) in enumerate(arch_tiers):
        ay = 1.38 + i * 1.38
        add_rounded_card(s8, 8.12, ay, 4.70, 1.24, C_LIGHT_CARD, border_rgb=col, border_pt=1.6, radius=0.10)
        add_rounded_card(s8, 8.12, ay, 0.14, 1.24, col, radius=0.03)
        add_text(s8, 8.38, ay + 0.08, 4.30, 0.32, ah, size=13.5, bold=True, color=C_INK)
        add_text(s8, 8.38, ay + 0.42, 4.30, 0.72, ab, size=10.5, color=C_MUTED_DARK)

    # ==================== SLIDE 9: 7. TECHNOLOGY STACK – PART 1 (DARK) ====================
    s9 = prs.slides.add_slide(blank)
    add_chrome(s9, True, "7. Technology Stack", 9, C_INDIGO)
    stack1 = [
        ("✓  Presentation Layer (UI/UX)", "React 18 & TypeScript (Modular SPA with React.lazy())\nTailwind CSS (Obsidian-Violet Dark & Light Modes)\nRecharts Interactive SVG Charts & Axios Interceptors", C_VIOLET),
        ("✓  Backend & REST API Core", "Python 3.12+ & FastAPI 0.115 Asynchronous Framework\nPydantic v2 Validation & Uvicorn ASGI Server\nPasslib Bcrypt Password Hashing & HS256 JWT Auth", C_CYAN),
        ("✓  Database & Async Storage", "PostgreSQL 16 (with Zero-Config SQLite Dev Fallback)\nSQLAlchemy 2.0 ORM (5 Normalized Tables) & Alembic\nRedis 7 Message Broker, Celery 5.4 & Boto3 S3 Support", C_EMERALD),
        ("✓  Data Science, ML & PDF", "Pandas 2.2 & NumPy 2.2 Vectorized Data Processing\nScikit-learn 1.6, XGBoost 2.1 & SciPy ML Models\nMatplotlib 3.10 & ReportLab 4.2 PDF Synthesis", C_AMBER),
    ]
    for i, (sh, sb, col) in enumerate(stack1):
        sx = 0.65 + (i % 2) * 6.12
        sy = 1.48 + (i // 2) * 2.72
        add_rounded_card(s9, sx, sy, 5.90, 2.48, C_DARK_CARD, border_rgb=col, border_pt=1.8, radius=0.08)
        add_rounded_card(s9, sx, sy, 5.90, 0.12, col, radius=0.02)
        add_text(s9, sx + 0.24, sy + 0.24, 5.42, 0.42, sh, size=16, bold=True, color=col)
        add_text(s9, sx + 0.24, sy + 0.78, 5.42, 1.50, sb, size=13, color=C_WHITE)

    # ==================== SLIDE 10: 7. TECHNOLOGY STACK – PART 2 (LIGHT) ====================
    s10 = prs.slides.add_slide(blank)
    add_chrome(s10, False, "7. Technology Stack (Cont.)", 10, C_CYAN)
    stack2 = [
        ("✓  Testing & Static Quality", "Pytest 8.3 (7/7 Backend Service & Pipeline Tests Passed)\nVitest 2.1 (4/4 Frontend Error Handling Tests Passed)\nRuff Python Linter & Strict TypeScript (tsc --noEmit)", C_EMERALD),
        ("✓  Version Control & Collaboration", "Git & GitHub Version Control (hiral1609/InsightAI)\nClean Team Commits: Arham, Divyanshu, Hariom, Hiral", C_PURPLE),
        ("✓  DevOps & Cloud Deployment", "Docker & Docker Compose 5-Container Stack\nVercel Edge CDN (Frontend) & Render Docker Cloud (API)\nGitHub Actions CI/CD Automated Build & Lint Pipelines", C_CYAN),
        ("✓  Developer & API Tooling", "Visual Studio Code IDE & OpenAPI 3.1 Swagger (/docs)\nuseBackendWarmup Keep-Alive Hook for Cold Start Relief", C_AMBER),
    ]
    for i, (sh, sb, col) in enumerate(stack2):
        sx = 0.65 + (i % 2) * 6.12
        sy = 1.48 + (i // 2) * 2.72
        add_rounded_card(s10, sx, sy, 5.90, 2.48, C_LIGHT_CARD, border_rgb=col, border_pt=1.8, radius=0.08)
        add_rounded_card(s10, sx, sy, 5.90, 0.12, col, radius=0.02)
        add_text(s10, sx + 0.24, sy + 0.24, 5.42, 0.42, sh, size=16, bold=True, color=col)
        add_text(s10, sx + 0.24, sy + 0.78, 5.42, 1.50, sb, size=13, color=C_INK)

    # ==================== SLIDE 11: 8. DOMAIN APPLICATIONS (DARK) ====================
    add_colorful_cards(
        prs, True, 11, "8. Domain Applications", C_AMBER,
        [
            ("i  •  E-Commerce & D2C", "Automate messy order sheet hygiene, track AOV and product margins, pinpoint VIP shoppers, and forecast peak seasonal demand.", C_VIOLET),
            ("ii  •  SaaS Startups", "Monitor monthly recurring revenue trajectories, detect sudden daily drops via Isolation Forest, and trigger At-Risk win-back campaigns.", C_CYAN),
            ("iii  •  Retail & Distributors", "Compare territory and category performance with instant multi-filter dashboards and generate boardroom PDFs without SQL.", C_EMERALD),
            ("iv  •  Finance & Operations", "Query sales totals safely in plain English via Ask InsightAI backed by verified Pandas figures and 4 predictive ML estimators.", C_AMBER),
        ],
        intro="InsightAI powers data-driven decisions across multiple commercial domains:",
    )

    # ==================== SLIDE 12: 9. TESTING & PERFORMANCE (LIGHT) ====================
    s12 = prs.slides.add_slide(blank)
    add_chrome(s12, False, "9. Testing & Performance", 12, C_EMERALD)

    metrics = [
        ("7 / 7", "Backend Pytest Passed", C_EMERALD),
        ("4 / 4", "Frontend Vitest Passed", C_INDIGO),
        ("11.7 ms", "Messy CSV Cleanup (99.11%)", C_CYAN),
        ("65.0 ms", "6-KPI Overview Compute", C_PURPLE),
    ]
    for i, (mv, ml, col) in enumerate(metrics):
        mx = 0.65 + i * 3.06
        add_rounded_card(s12, mx, 1.38, 2.86, 1.15, C_LIGHT_CARD, border_rgb=col, border_pt=1.8, radius=0.10)
        add_text(s12, mx + 0.14, 1.46, 2.58, 0.48, mv, size=23, bold=True, color=col, align=PP_ALIGN.CENTER)
        add_text(s12, mx + 0.14, 2.00, 2.58, 0.36, ml, size=10.5, bold=True, color=C_MUTED_DARK, align=PP_ALIGN.CENTER)

    tests = [
        ("✓  Unit & Service Testing", "Validated deduplication, currency coercion, role mapping heuristics, KPI variance, ML safety guards & Axios error extractors.", C_INDIGO),
        ("✓  Integration & Security", "Verified Vercel HTTP 200, Render /health & /docs HTTP 200, HS256 JWT HTTP 401/403 isolation & end-to-end PDF streaming.", C_EMERALD),
        ("✓  ML & UI Responsiveness", "Forecasting & K-Means run in 19–506 ms; React.lazy() splitting + /health warmup pings minimize Vercel-to-Render cold starts.", C_CYAN),
        ("✓  Static Lint & Builds", "Zero-warning Ruff backend checks paired with strict tsc && vite build production verification before deployment.", C_AMBER),
    ]
    for i, (th, tb, col) in enumerate(tests):
        ty = 2.75 + i * 1.02
        add_rounded_card(s12, 0.65, ty, 12.03, 0.88, C_LIGHT_CARD, border_rgb=col, border_pt=1.4, radius=0.12)
        add_pill(s12, 0.85, ty + 0.24, 2.75, 0.40, th, col, C_WHITE, font_pt=10.5)
        add_text(s12, 3.80, ty + 0.10, 8.65, 0.68, tb, size=12.5, color=C_INK, anchor=MSO_ANCHOR.MIDDLE)

    # ==================== SLIDE 13: 10. RESULTS & ADVANTAGES (DARK + VISUALS) ====================
    s13 = prs.slides.add_slide(blank)
    add_chrome(s13, True, "10. Results & Advantages", 13, C_CYAN)

    res_pts = [
        ("Live Demo Workspace ($2.35M)", "1,503 orders, 65 buyers, $1.22M profit (52.09% margin) & $1,562.19 AOV updated dynamically.", C_VIOLET),
        ("Forecasting & RFM Accuracy", "Random Forest lowest MAE ($5,315); Linear lowest MAPE (35.85%); VIP 10 buyers drive 43.78% revenue.", C_EMERALD),
        ("Zero-Hallucination Chat & PDF", "Ask InsightAI cites Enterprise CRM Pro ($608,065.18) in 494.6 ms; ReportLab exports crisp PDFs.", C_CYAN),
        ("Zero-Cost Accessible Hosting", "Replaces paid BI suites with instant 1-Click Demo exploration & clean Vercel/Render deployment.", C_AMBER),
    ]
    for i, (rh, rb, col) in enumerate(res_pts):
        ry = 1.38 + i * 1.36
        add_rounded_card(s13, 0.55, ry, 6.20, 1.20, C_DARK_CARD, border_rgb=col, border_pt=1.6, radius=0.10)
        add_rounded_card(s13, 0.55, ry, 0.14, 1.20, col, radius=0.03)
        add_text(s13, 0.82, ry + 0.10, 5.75, 0.34, rh, size=14, bold=True, color=col)
        add_text(s13, 0.82, ry + 0.48, 5.75, 0.62, rb, size=11.5, color=C_MUTED_LIGHT)

    add_rounded_card(s13, 6.95, 1.38, 5.83, 2.62, C_DARK_CARD, border_rgb=C_VIOLET, border_pt=1.6, radius=0.04)
    add_fit_picture(s13, SHOTS / "executive-dashboard.jpg", 7.05, 1.46, 5.63, 2.46)

    add_rounded_card(s13, 6.95, 4.14, 5.83, 2.52, C_LIGHT_CARD, border_rgb=C_CYAN, border_pt=1.6, radius=0.04)
    add_fit_picture(s13, ASSETS / "fig12_forecast_results.png", 7.05, 4.22, 5.63, 2.36)

    # ==================== SLIDE 14: 11. CONCLUSION & FUTURE SCOPE (LIGHT) ====================
    s14 = prs.slides.add_slide(blank)
    add_chrome(s14, False, "11. Conclusion & Future Scope", 14, C_PURPLE)

    add_rounded_card(s14, 0.65, 1.50, 5.80, 5.20, C_LIGHT_CARD, border_rgb=C_INDIGO, border_pt=2.0, radius=0.06)
    add_rounded_card(s14, 0.65, 1.50, 5.80, 0.14, C_INDIGO, radius=0.02)
    add_pill(s14, 0.92, 1.85, 1.85, 0.36, "CONCLUSION", C_INDIGO, C_WHITE, font_pt=10.5)
    add_text(s14, 0.92, 2.42, 5.26, 3.95,
             "InsightAI successfully bridges raw operational spreadsheets and predictive decision intelligence inside one modern, zero-license SaaS web platform.\n\n"
             "By unifying deterministic Pandas data hygiene, interactive KPI analytics, 4-model ML forecasting, K-Means RFM cohorts, Isolation Forest anomaly detection, grounded Ask InsightAI Q&A, and ReportLab PDF export—verified via Pytest, Vitest & live cloud deploy—it equips teams with fast, trustworthy intelligence.",
             size=13.5, color=C_INK)

    add_rounded_card(s14, 6.88, 1.50, 5.80, 5.20, C_LIGHT_CARD, border_rgb=C_EMERALD, border_pt=2.0, radius=0.06)
    add_rounded_card(s14, 6.88, 1.50, 5.80, 0.14, C_EMERALD, radius=0.02)
    add_pill(s14, 7.15, 1.85, 2.10, 0.36, "FUTURE SCOPE", C_EMERALD, C_WHITE, font_pt=10.5)
    roadmap = [
        ("Live Cloud Connectors", "OAuth sync with Shopify, Stripe, WooCommerce & Google Sheets.", C_PURPLE),
        ("Scheduled PDF Digests", "Weekly Celery Beat emails & Slack anomaly notifications.", C_CYAN),
        ("Prophet Regressors", "Holiday & promotional event flags for multi-quarter planning.", C_AMBER),
        ("Team RBAC Workspaces", "Organization viewer/editor roles with encrypted audit logs.", C_ROSE),
    ]
    for i, (rh, rb, col) in enumerate(roadmap):
        ry = 2.45 + i * 1.02
        add_rounded_card(s14, 7.15, ry, 5.26, 0.86, RGBColor(248, 250, 252), border_rgb=col, border_pt=1.3, radius=0.12)
        add_text(s14, 7.35, ry + 0.08, 4.86, 0.30, rh, size=13, bold=True, color=col)
        add_text(s14, 7.35, ry + 0.40, 4.86, 0.38, rb, size=11, color=C_MUTED_DARK)

    # ==================== SLIDE 15: GITHUB LINK (DARK HERO) ====================
    s15 = prs.slides.add_slide(blank)
    add_chrome(s15, True, "GitHub & Live Deployment Links", 15, C_VIOLET)

    links = [
        ("GITHUB REPOSITORY", "https://github.com/hiral1609/InsightAI", "Complete Full-Stack Source Code, Docker Compose, Tests & 58-Page Report PDF", C_VIOLET),
        ("LIVE WEB APPLICATION (VERCEL)", "https://insight-ai-opal-five.vercel.app", "Interactive React 18 SPA with 1-Click Demo Workspace (No Setup Required)", C_CYAN),
        ("LIVE BACKEND API & SWAGGER DOCS (RENDER)", "https://insightai-backend-xcbq.onrender.com/docs", "FastAPI OpenAPI 3.1 Interactive Endpoints & /health Probe", C_EMERALD),
    ]
    for i, (lbl, url, desc, col) in enumerate(links):
        ly = 1.55 + i * 1.72
        add_rounded_card(s15, 1.15, ly, 11.03, 1.48, C_DARK_CARD, border_rgb=col, border_pt=2.0, radius=0.10)
        add_pill(s15, 1.45, ly + 0.18, 4.35, 0.30, lbl, col, C_WHITE, font_pt=9.5)
        add_text(s15, 1.45, ly + 0.54, 10.40, 0.46, url, size=20, bold=True, color=C_SKY)
        add_text(s15, 1.45, ly + 1.04, 10.40, 0.32, desc, size=11.5, color=C_MUTED_LIGHT)

    # ==================== SLIDE 16: REFERENCES (LIGHT) ====================
    add_colorful_cards(
        prs, False, 16, "REFERENCES", C_INDIGO,
        [
            ("[1]", "S. Ramírez, \"FastAPI: Modern, high-performance Python web framework for building APIs,\" 2024. Available: https://fastapi.tiangolo.com", C_PURPLE),
            ("[2]", "T. Chen and C. Guestrin, \"XGBoost: A Scalable Tree Boosting System,\" Proc. 22nd ACM SIGKDD Int. Conf. Knowledge Discovery & Data Mining, pp. 785–794.", C_INDIGO),
            ("[3]", "F. Pedregosa et al., \"Scikit-learn: Machine Learning in Python,\" Journal of Machine Learning Research (JMLR), vol. 12, pp. 2825–2830.", C_CYAN),
            ("[4]", "F. T. Liu, K. M. Ting, and Z.-H. Zhou, \"Isolation Forest,\" Proc. 8th IEEE Int. Conf. Data Mining (ICDM), pp. 413–422.", C_EMERALD),
            ("[5]", "React 18, Pandas, SQLAlchemy 2.0 & ReportLab Official Documentation. Available: react.dev  |  pandas.pydata.org  |  docs.reportlab.com", C_AMBER),
        ],
    )

    # ==================== SLIDE 17: THANK YOU / ANY QUERIES (DARK HERO) ====================
    s17 = prs.slides.add_slide(blank)
    add_chrome(s17, True, None, 17, C_EMERALD)

    add_rounded_card(s17, 1.85, 1.65, 9.63, 4.70, C_DARK_CARD, border_rgb=C_VIOLET, border_pt=2.2, radius=0.08)
    add_pill(s17, 4.86, 1.98, 3.60, 0.34, "LIVE DEMO READY", C_EMERALD, C_WHITE, font_pt=10.5)
    add_text(s17, 2.15, 2.55, 9.03, 1.15, "~ Thank You ~", size=54, bold=True, color=C_WHITE,
             align=PP_ALIGN.CENTER, font="Palatino Linotype")
    add_text(s17, 2.15, 3.82, 9.03, 0.95, "Any Queries ?", size=44, bold=True, color=C_CORAL,
             align=PP_ALIGN.CENTER, font="Palatino Linotype")
    add_pill(s17, 2.75, 5.25, 7.83, 0.44,
             "Arham Mehta  •  Divyanshu Patil  •  Hariom Patidar  •  Hiral Shah   |   AITR Indore",
             C_PURPLE, C_WHITE, font_pt=11.5)

    prs.save(str(OUT_PPT))
    print("Rebuilt colorful 17-slide Showcase PPTX:", OUT_PPT, "| Slides:", len(prs.slides))


if __name__ == "__main__":
    build_deck()
