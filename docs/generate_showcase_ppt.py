from pathlib import Path
import numpy as np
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

# Vibrant SaaS Obsidian-Violet + Cyan + Emerald + Amber Palette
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


def make_gradient_backgrounds():
    W, H = 1600, 900
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    nx = xx / W
    ny = yy / H

    # 1. Lush Dark Obsidian-Violet + Cyan/Magenta Ambient Glows
    base = np.zeros((H, W, 3), dtype=np.float32)
    base[:, :, 0] = 10 + 18 * nx
    base[:, :, 1] = 8 + 10 * (1 - ny)
    base[:, :, 2] = 28 + 30 * (1 - ny)
    # Violet orb top-right
    d1 = np.exp(-(((nx - 0.82) ** 2) / 0.14 + ((ny - 0.18) ** 2) / 0.18))
    base[:, :, 0] += 88 * d1
    base[:, :, 1] += 32 * d1
    base[:, :, 2] += 155 * d1
    # Cyan glow bottom-left
    d2 = np.exp(-(((nx - 0.14) ** 2) / 0.12 + ((ny - 0.86) ** 2) / 0.15))
    base[:, :, 0] += 8 * d2
    base[:, :, 1] += 76 * d2
    base[:, :, 2] += 108 * d2
    Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).save(BG_DARK)

    # 2. Luminous Soft Lavender -> Sky Ice Gradient
    lbase = np.zeros((H, W, 3), dtype=np.float32)
    lbase[:, :, 0] = 247 - 12 * nx
    lbase[:, :, 1] = 245 - 3 * (1 - ny)
    lbase[:, :, 2] = 255 - 2 * ny
    ld1 = np.exp(-(((nx - 0.90) ** 2) / 0.20 + ((ny - 0.12) ** 2) / 0.22))
    lbase[:, :, 0] -= 18 * ld1
    lbase[:, :, 1] -= 8 * ld1
    ld2 = np.exp(-(((nx - 0.10) ** 2) / 0.22 + ((ny - 0.90) ** 2) / 0.20))
    lbase[:, :, 0] -= 14 * ld2
    Image.fromarray(np.clip(lbase, 0, 255).astype(np.uint8)).save(BG_LIGHT)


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


def add_text(slide, x, y, w, h, text, size=14, color=C_WHITE, bold=False, align=PP_ALIGN.LEFT, font="Segoe UI"):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Pt(2)
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = text
    r.font.name = font
    r.font.bold = bold
    r.font.size = Pt(size)
    r.font.color.rgb = color
    return tb


def add_slide_chrome(slide, dark: bool, tag: str, title: str, subtitle: str, page_num: int, accent=C_VIOLET):
    bg = BG_DARK if dark else BG_LIGHT
    slide.shapes.add_picture(str(bg), Inches(0), Inches(0), width=Inches(13.333), height=Inches(7.5))

    # Top accent bar + pill tag
    add_pill(slide, 0.55, 0.34, 2.35, 0.30, tag.upper(), accent, C_WHITE, font_pt=9.5)
    add_text(slide, 0.55, 0.70, 9.6, 0.56, title, size=27, bold=True, color=C_WHITE if dark else C_INK)
    if subtitle:
        add_text(slide, 0.55, 1.22, 10.2, 0.32, subtitle, size=12.5, color=C_MUTED_LIGHT if dark else C_MUTED_DARK)

    # Top-right compact Acropolis + IT frosted badge
    badge_bg = RGBColor(255, 255, 255) if dark else RGBColor(255, 255, 255)
    add_rounded_card(slide, 11.15, 0.28, 1.68, 0.72, badge_bg, border_rgb=RGBColor(226, 232, 240), border_pt=1.0, radius=0.18)
    add_fit_picture(slide, ACROPOLIS_LOGO, 11.23, 0.32, 0.80, 0.64)
    add_fit_picture(slide, IT_LOGO, 12.14, 0.33, 0.60, 0.62)

    # Bottom sleek footer bar + slide pill
    foot_col = RGBColor(148, 163, 184) if dark else RGBColor(100, 116, 139)
    add_text(slide, 0.55, 7.08, 9.5, 0.28,
             "InsightAI  |  AI-Powered Business Intelligence Platform  •  Acropolis Institute of Technology & Research, Indore",
             size=9.5, color=foot_col)
    add_pill(slide, 12.15, 7.04, 0.68, 0.30, f"{page_num:02d}", accent, C_WHITE, font_pt=10.5)


def build_showcase():
    make_gradient_backgrounds()
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # ==================== SLIDE 1: HERO TITLE SLIDE (DARK) ====================
    s1 = prs.slides.add_slide(blank)
    s1.shapes.add_picture(str(BG_DARK), Inches(0), Inches(0), width=Inches(13.333), height=Inches(7.5))

    # Top frosted institute badge + pill
    add_rounded_card(s1, 0.55, 0.36, 2.25, 0.84, C_WHITE, radius=0.16)
    add_fit_picture(s1, ACROPOLIS_LOGO, 0.65, 0.41, 1.05, 0.74)
    add_fit_picture(s1, IT_LOGO, 1.88, 0.42, 0.78, 0.72)
    add_pill(s1, 3.05, 0.58, 3.35, 0.34, "MAJOR PROJECT PRESENTATION  •  2026-27", C_PURPLE, C_WHITE, font_pt=9.5)

    # Left headline hero
    add_text(s1, 0.55, 1.55, 6.4, 0.85, "InsightAI", size=48, bold=True, color=C_WHITE)
    add_text(s1, 0.55, 2.38, 6.5, 1.05, "Turn Business Data Into\nIntelligent Decisions", size=27, bold=True, color=C_SKY)
    add_text(s1, 0.55, 3.55, 6.3, 0.95,
             "End-to-end SaaS BI platform combining automated messy-CSV cleaning, 4-model ML revenue forecasting, K-Means RFM cohorts, Isolation Forest anomalies, zero-hallucination Ask InsightAI, and instant ReportLab PDFs.",
             size=12.5, color=C_MUTED_LIGHT)

    # Highlight stat pills row
    for idx, (lbl, col) in enumerate([
        ("XGBoost + RFM ML", C_PURPLE),
        ("Zero-Hallucination AI", C_CYAN),
        ("Live Vercel + Render", C_EMERALD),
    ]):
        add_pill(s1, 0.55 + idx * 2.12, 4.62, 1.98, 0.34, lbl, col, C_WHITE, font_pt=10)

    # Right framed live hero screenshot
    add_rounded_card(s1, 7.12, 1.38, 5.72, 3.55, C_DARK_CARD, border_rgb=C_VIOLET, border_pt=2.0, radius=0.05)
    add_fit_picture(s1, SHOTS / "landing-hero.jpg", 7.22, 1.48, 5.52, 3.35)

    # Bottom metadata cards (Presented By & Guided By)
    add_rounded_card(s1, 0.55, 5.25, 6.85, 1.82, C_DARK_CARD, border_rgb=RGBColor(79, 70, 229), border_pt=1.3, radius=0.08)
    add_text(s1, 0.75, 5.36, 4.0, 0.30, "PRESENTED BY (B.TECH IT)", size=10.5, bold=True, color=C_SKY)
    team = [
        ("Arham Mehta", "0827IT231031"),
        ("Divyanshu Patil", "0827IT231044"),
        ("Hariom Patidar", "0827IT231049"),
        ("Hiral Shah", "0827IT231056"),
    ]
    for i, (nm, rl) in enumerate(team):
        col_x = 0.75 if i < 2 else 4.05
        row_y = 5.74 + (i % 2) * 0.56
        add_pill(s1, col_x, row_y, 0.24, 0.24, str(i + 1), C_PURPLE, C_WHITE, font_pt=9.5)
        add_text(s1, col_x + 0.32, row_y - 0.04, 2.8, 0.42, f"{nm}\n{rl}", size=11, bold=True, color=C_WHITE)

    add_rounded_card(s1, 7.62, 5.25, 5.22, 1.82, C_DARK_CARD, border_rgb=C_EMERALD, border_pt=1.3, radius=0.08)
    add_text(s1, 7.82, 5.36, 4.8, 0.30, "GUIDED & COORDINATED BY", size=10.5, bold=True, color=C_EMERALD)
    add_text(s1, 7.82, 5.72, 4.8, 1.25,
             "Internal Guide:  Prof. Ankita Agrawal\nExternal Guide:  Mr. Naman Jagtap\nProject Coordinator:  Prof. Deepak Singh Chouhan",
             size=12, bold=True, color=C_WHITE)

    # ==================== SLIDE 2: TEAM OWNERSHIP & FLOW (LIGHT) ====================
    s2 = prs.slides.add_slide(blank)
    add_slide_chrome(s2, False, "Presentation Roadmap", "Agenda & Team Engineering Ownership",
                     "Modular responsibility matrix across ingestion, frontend UX, ML backend, and conversational reporting.", 2, C_INDIGO)

    cards = [
        ("01", "Arham Mehta", "0827IT231031", "Data Hygiene & KPIs",
         "• Problem statement & comparison\n• DataProcessor cleaner (11.7 ms)\n• 9-role heuristic inference\n• AnalyticsEngine (6 live KPIs)", C_EMERALD),
        ("02", "Hiral Shah", "0827IT231056", "Frontend & UI/UX",
         "• React 18 + TypeScript + Tailwind\n• Obsidian Dark / Light theming\n• React.lazy() bundle splitting\n• /health cold-start warmup ping", C_PURPLE),
        ("03", "Hariom Patidar", "0827IT231049", "Backend, ML & Cloud",
         "• FastAPI 22 routes + JWT security\n• 4 Forecasting ML models + 90% CI\n• K-Means RFM & Isolation Forest\n• Docker, Vercel & Render deploy", C_CYAN),
        ("04", "Divyanshu Patil", "0827IT231044", "AI Chat, PDF & Demo",
         "• Zero-hallucination Ask InsightAI\n• ReportLab + Matplotlib PDF export\n• 7/7 Pytest & 4/4 Vitest QA\n• End-to-End Live Web Demo", C_AMBER),
    ]
    for i, (num, nm, roll, role, desc, col) in enumerate(cards):
        cx = 0.55 + i * 3.12
        add_rounded_card(s2, cx, 1.85, 2.92, 4.75, C_LIGHT_CARD, border_rgb=col, border_pt=2.0, radius=0.06)
        add_rounded_card(s2, cx, 1.85, 2.92, 0.14, col, radius=0.02)
        add_pill(s2, cx + 0.22, 2.22, 0.62, 0.36, num, col, C_WHITE, font_pt=13)
        add_text(s2, cx + 0.22, 2.72, 2.5, 0.40, nm, size=16.5, bold=True, color=C_INK)
        add_text(s2, cx + 0.22, 3.10, 2.5, 0.28, roll, size=11, bold=True, color=col)
        add_pill(s2, cx + 0.22, 3.48, 2.48, 0.34, role, RGBColor(241, 245, 249), C_INK, font_pt=10.5)
        add_text(s2, cx + 0.22, 4.02, 2.5, 2.35, desc, size=12, color=C_MUTED_DARK)

    # ==================== SLIDE 3: PROBLEM VS INSIGHTAI (DARK) ====================
    s3 = prs.slides.add_slide(blank)
    add_slide_chrome(s3, True, "Core Motivation", "Traditional Workflow Traps vs. InsightAI",
                     "Why growing e-commerce and SaaS teams replace manual sheets and risky AI wrappers with InsightAI.", 3, C_ROSE)

    add_rounded_card(s3, 0.55, 1.80, 5.95, 4.90, RGBColor(32, 16, 36), border_rgb=C_ROSE, border_pt=1.8, radius=0.05)
    add_pill(s3, 0.80, 2.02, 2.9, 0.34, "THE OLD BOTTLENECKS", C_ROSE, C_WHITE, font_pt=10.5)
    old_pts = [
        ("Manual Spreadsheet Chaos:", "Hours wasted fixing currency symbols, duplicates, mixed dates, and missing nulls."),
        ("Costly Legacy BI Seats:", "PowerBI / Tableau require per-user licenses and separate Python bridges for ML."),
        ("LLM Numeric Hallucinations:", "Generic AI chat wrappers guess totals without verified DataFrame execution."),
        ("No Forward-Looking Alerts:", "Static sheets cannot run XGBoost forecasts, K-Means RFM, or anomaly detection."),
    ]
    for i, (h, b) in enumerate(old_pts):
        y = 2.60 + i * 1.00
        add_rounded_card(s3, 0.80, y, 5.45, 0.86, RGBColor(45, 22, 48), radius=0.10)
        add_text(s3, 0.96, y + 0.08, 5.15, 0.30, h, size=13, bold=True, color=RGBColor(253, 164, 175))
        add_text(s3, 0.96, y + 0.38, 5.15, 0.44, b, size=11, color=C_MUTED_LIGHT)

    add_rounded_card(s3, 6.82, 1.80, 5.95, 4.90, RGBColor(16, 33, 44), border_rgb=C_EMERALD, border_pt=1.8, radius=0.05)
    add_pill(s3, 7.07, 2.02, 3.1, 0.34, "THE INSIGHTAI ADVANTAGE", C_EMERALD, C_WHITE, font_pt=10.5)
    new_pts = [
        ("One-Step Auto Hygiene (11.7 ms):", "Automatic currency scrubbing, deduplication, median imputation & 9-role mapping."),
        ("Built-In 4-Model ML Forecasting:", "Instant XGBoost, Random Forest, Linear & MA projections with 90% confidence."),
        ("Zero-Hallucination Ask InsightAI:", "Pre-computes Pandas metrics via compute_grounded_context() before answering."),
        ("Boardroom PDF + Free Hosting:", "One-click ReportLab PDF reports & multi-tenant cloud workspace at $0 license cost."),
    ]
    for i, (h, b) in enumerate(new_pts):
        y = 2.60 + i * 1.00
        add_rounded_card(s3, 7.07, y, 5.45, 0.86, RGBColor(19, 48, 56), radius=0.10)
        add_text(s3, 7.23, y + 0.08, 5.15, 0.30, h, size=13, bold=True, color=RGBColor(110, 231, 183))
        add_text(s3, 7.23, y + 0.38, 5.15, 0.44, b, size=11, color=C_MUTED_LIGHT)

    # ==================== SLIDE 4: FIVE-STAGE END-TO-END PIPELINE (LIGHT) ====================
    s4 = prs.slides.add_slide(blank)
    add_slide_chrome(s4, False, "System Overview", "Five-Stage End-to-End Intelligence Pipeline",
                     "From raw spreadsheet upload to predictive ML models, grounded Q&A, and downloadable PDFs.", 4, C_PURPLE)

    stages = [
        ("1. INGEST", "CSV / XLS / XLSX", C_PURPLE),
        ("2. CLEAN", "Dedupe & Roles", C_INDIGO),
        ("3. ANALYTICS", "6 Live KPIs", C_CYAN),
        ("4. ML SUITE", "XGB / RFM / Anom", C_EMERALD),
        ("5. OUTPUTS", "Chat & PDF", C_AMBER),
    ]
    for i, (st, sub, col) in enumerate(stages):
        sx = 0.55 + i * 2.48
        add_rounded_card(s4, sx, 1.72, 2.34, 0.78, col, radius=0.14)
        add_text(s4, sx + 0.10, 1.79, 2.14, 0.34, st, size=12.5, bold=True, color=C_WHITE, align=PP_ALIGN.CENTER)
        add_text(s4, sx + 0.10, 2.12, 2.14, 0.28, sub, size=10.5, color=C_WHITE, align=PP_ALIGN.CENTER)

    add_rounded_card(s4, 0.55, 2.70, 12.23, 4.12, C_LIGHT_CARD, border_rgb=RGBColor(203, 213, 225), border_pt=1.5, radius=0.04)
    add_fit_picture(s4, ASSETS / "fig1_block_diagram.png", 0.75, 2.80, 11.83, 3.92)

    # ==================== SLIDE 5: AUTO-CLEANING & AUTH WORKSPACE (DARK) ====================
    s5 = prs.slides.add_slide(blank)
    add_slide_chrome(s5, True, "Data Hygiene & Auth", "Automated Spreadsheet Cleaning & 1-Click Demo",
                     "Measured remediation performance on raw transactional exports + isolated JWT onboarding.", 5, C_EMERALD)

    stats = [
        ("225 -> 220", "Valid Rows Retained\n(5 Duplicates Removed)", C_CYAN),
        ("16 Nulls", "Imputed Automatically\n(Median / Label Fill)", C_VIOLET),
        ("99.11%", "Post-Clean Completeness\nScore Achieved", C_EMERALD),
        ("11.7 ms", "End-to-End Pandas Clean\n& Role Inference Time", C_AMBER),
    ]
    for i, (val, lbl, col) in enumerate(stats):
        sx = 0.55 + (i % 2) * 2.95
        sy = 1.80 + (i // 2) * 1.48
        add_rounded_card(s5, sx, sy, 2.78, 1.32, C_DARK_CARD, border_rgb=col, border_pt=1.8, radius=0.10)
        add_text(s5, sx + 0.18, sy + 0.14, 2.42, 0.52, val, size=24, bold=True, color=col)
        add_text(s5, sx + 0.18, sy + 0.68, 2.42, 0.54, lbl, size=10.5, color=C_MUTED_LIGHT)

    add_rounded_card(s5, 0.55, 4.82, 5.73, 1.98, C_DARK_CARD2, border_rgb=RGBColor(99, 102, 241), border_pt=1.2, radius=0.08)
    add_text(s5, 0.78, 4.94, 5.30, 1.75,
             "✓  9 Semantic Roles Auto-Detected: order_id, date, customer, product, category, region, quantity, revenue, profit\n"
             "✓  Secure Tenant Isolation: Salted Passlib bcrypt + HS256 JWT tokens + user-editable column mapping overrides",
             size=12, color=C_WHITE)

    add_rounded_card(s5, 6.55, 1.80, 6.23, 5.00, C_DARK_CARD, border_rgb=C_VIOLET, border_pt=2.0, radius=0.05)
    add_fit_picture(s5, ASSETS / "auth-ui.jpg", 6.68, 1.95, 5.97, 4.70)

    # ==================== SLIDE 6: LIVE EXECUTIVE DASHBOARD (DARK) ====================
    s6 = prs.slides.add_slide(blank)
    add_slide_chrome(s6, True, "Live Telemetry", "Executive Analytics Dashboard ($2.35M Demo)",
                     "Real-time KPI aggregation across 1,503 orders and 65 customers with dynamic multi-dimensional filters.", 6, C_CYAN)

    kpis = [
        ("TOTAL REVENUE", "$2.35M", "+16.99%", C_VIOLET),
        ("UNITS SOLD", "6,331", "+20.52%", C_INDIGO),
        ("TOTAL PROFIT", "$1.22M", "+16.51%", C_EMERALD),
        ("TOTAL ORDERS", "1,503", "+10.50%", C_CYAN),
        ("AVG ORDER VALUE", "$1,562.19", "+5.87%", C_SKY),
        ("PROFIT MARGIN", "52.09%", "65 Buyers", C_AMBER),
    ]
    for i, (k, v, chg, col) in enumerate(kpis):
        kx = 0.55 + i * 2.06
        add_rounded_card(s6, kx, 1.75, 1.94, 1.15, C_DARK_CARD, border_rgb=col, border_pt=1.6, radius=0.10)
        add_text(s6, kx + 0.12, 1.83, 1.70, 0.25, k, size=8.5, bold=True, color=C_MUTED_LIGHT)
        add_text(s6, kx + 0.12, 2.08, 1.70, 0.42, v, size=20, bold=True, color=C_WHITE)
        add_text(s6, kx + 0.12, 2.54, 1.70, 0.25, chg, size=10, bold=True, color=col)

    add_rounded_card(s6, 0.55, 3.06, 12.23, 3.82, C_DARK_CARD, border_rgb=C_CYAN, border_pt=2.0, radius=0.04)
    add_fit_picture(s6, SHOTS / "executive-dashboard.jpg", 0.68, 3.16, 11.97, 3.62)

    # ==================== SLIDE 7: 4-TIER ARCHITECTURE & TECH STACK (LIGHT) ====================
    s7 = prs.slides.add_slide(blank)
    add_slide_chrome(s7, False, "Architecture & Stack", "Four-Tier Technical Architecture & Performance",
                     "Clean separation of React SPA state, FastAPI ASGI security, ML pipelines, and PostgreSQL storage.", 7, C_INDIGO)

    add_rounded_card(s7, 0.55, 1.75, 7.15, 5.05, C_LIGHT_CARD, border_rgb=C_INDIGO, border_pt=1.6, radius=0.04)
    add_fit_picture(s7, ASSETS / "fig3_architecture.png", 0.68, 1.88, 6.89, 4.78)

    tiers = [
        ("Frontend SPA & UX", "React 18, TypeScript, Vite 6, Tailwind, Recharts\n• React.lazy() bundle splitting & /health warmup ping", C_PURPLE),
        ("FastAPI ASGI Gateway", "Python 3.12+, FastAPI, Pydantic v2, Uvicorn\n• 22 REST routes with HS256 JWT & CORS guards", C_CYAN),
        ("ML & Analytics Core", "Pandas 2.2, Scikit-learn 1.6, XGBoost 2.1, SciPy\n• Sub-second aggregations + ReportLab PDF", C_EMERALD),
        ("Database & Workers", "PostgreSQL 16 (SQLite fallback), SQLAlchemy 2.0\n• Celery 5.4 + Redis 7 + Docker Compose", C_AMBER),
    ]
    for i, (t, d, col) in enumerate(tiers):
        ty = 1.75 + i * 1.30
        add_rounded_card(s7, 7.95, ty, 4.83, 1.15, C_LIGHT_CARD, border_rgb=col, border_pt=1.6, radius=0.10)
        add_rounded_card(s7, 7.95, ty, 0.14, 1.15, col, radius=0.02)
        add_text(s7, 8.20, ty + 0.10, 4.45, 0.32, t, size=13.5, bold=True, color=C_INK)
        add_text(s7, 8.20, ty + 0.44, 4.45, 0.62, d, size=10.5, color=C_MUTED_DARK)

    # ==================== SLIDE 8: ML PIPELINE ARCHITECTURE (DARK) ====================
    s8 = prs.slides.add_slide(blank)
    add_slide_chrome(s8, True, "Predictive Intelligence", "Unified Machine Learning Pipeline Architecture",
                     "Parallel feature engineering tracks powering forecasting, customer clustering, and outlier detection.", 8, C_VIOLET)

    add_rounded_card(s8, 0.55, 1.75, 12.23, 3.65, C_LIGHT_CARD, border_rgb=C_VIOLET, border_pt=2.0, radius=0.04)
    add_fit_picture(s8, ASSETS / "fig_ml_pipeline.png", 0.72, 1.85, 11.89, 3.45)

    tracks = [
        ("Track A: Sales Forecasting", "Lag-1/7/14 + Fourier seasonal harmonics across 4 regressors (7 / 30 / 90 days).", C_PURPLE),
        ("Track B: RFM Clustering", "StandardScaler Z-norms + K-Means (k=5) ranking VIP, Loyal, Potential, At-Risk & Lost.", C_CYAN),
        ("Track C: Anomaly Surveillance", "Isolation Forest (3% / 5% / 10%) verified via Z-score > 2.5 and 1.5x IQR bounds.", C_EMERALD),
    ]
    for i, (th, tb_txt, col) in enumerate(tracks):
        tx = 0.55 + i * 4.14
        add_rounded_card(s8, tx, 5.56, 3.95, 1.25, C_DARK_CARD, border_rgb=col, border_pt=1.6, radius=0.10)
        add_text(s8, tx + 0.16, 5.66, 3.63, 0.34, th, size=13, bold=True, color=col)
        add_text(s8, tx + 0.16, 6.02, 3.63, 0.68, tb_txt, size=10.5, color=C_MUTED_LIGHT)

    # ==================== SLIDE 9: SALES FORECASTING BENCHMARKS (LIGHT) ====================
    s9 = prs.slides.add_slide(blank)
    add_slide_chrome(s9, False, "Time-Series Forecasting", "Multi-Model Sales Forecasting & 90% Confidence",
                     "Verified 180-day benchmark across XGBoost, Random Forest, Linear Regression & Moving Average.", 9, C_PURPLE)

    add_rounded_card(s9, 0.55, 1.75, 6.65, 5.05, C_LIGHT_CARD, border_rgb=C_PURPLE, border_pt=1.8, radius=0.04)
    add_fit_picture(s9, ASSETS / "fig12_forecast_results.png", 0.68, 1.88, 6.39, 4.78)

    # Model table card on right
    add_rounded_card(s9, 7.42, 1.75, 5.36, 3.25, C_LIGHT_CARD, border_rgb=RGBColor(203, 213, 225), border_pt=1.4, radius=0.06)
    add_text(s9, 7.62, 1.88, 4.96, 0.36, "180-Day Benchmark Metrics ($16.99K Avg/Day)", size=13, bold=True, color=C_INK)
    rows = [
        ("XGBoost Regressor", "MAE $5,839", "MAPE 49.47%", "499 ms", C_VIOLET),
        ("Random Forest", "MAE $5,315 ★", "MAPE 41.24%", "416 ms", C_EMERALD),
        ("Linear Regression", "MAE $6,179", "MAPE 35.85% ★", "27 ms", C_CYAN),
        ("Moving Average", "RMSE $6,553 ★", "MAPE 39.96%", "19 ms", C_AMBER),
    ]
    for i, (m, e1, e2, rt, col) in enumerate(rows):
        ry = 2.34 + i * 0.62
        add_rounded_card(s9, 7.62, ry, 4.96, 0.52, RGBColor(248, 250, 252), border_rgb=col, border_pt=1.2, radius=0.15)
        add_text(s9, 7.76, ry + 0.11, 1.85, 0.30, m, size=11, bold=True, color=C_INK)
        add_text(s9, 9.60, ry + 0.11, 1.15, 0.30, e1, size=10.5, bold=True, color=col)
        add_text(s9, 10.75, ry + 0.11, 1.12, 0.30, e2, size=10.5, color=C_MUTED_DARK)
        add_text(s9, 11.88, ry + 0.11, 0.65, 0.30, rt, size=10, bold=True, color=C_INK, align=PP_ALIGN.RIGHT)

    add_rounded_card(s9, 7.42, 5.18, 5.36, 1.62, RGBColor(238, 242, 255), border_rgb=C_INDIGO, border_pt=1.5, radius=0.08)
    add_text(s9, 7.64, 5.30, 4.92, 1.38,
             "Why Expose All 4 Models?\n"
             "Non-linear ensembles (Random Forest & XGBoost) adapt cleanly to intra-week surges, while Linear & Moving Average smooth noisy promotional swings—giving planners full sensitivity bounds.",
             size=11.5, bold=False, color=C_INK)

    # ==================== SLIDE 10: RFM SEGMENTATION & UI (DARK) ====================
    s10 = prs.slides.add_slide(blank)
    add_slide_chrome(s10, True, "Customer Intelligence", "K-Means RFM Segmentation & Pareto Insights",
                     "65 unique buyer accounts clustered dynamically into 5 actionable lifecycle tiers.", 10, C_AMBER)

    add_rounded_card(s10, 0.55, 1.75, 6.25, 3.80, C_DARK_CARD, border_rgb=C_VIOLET, border_pt=1.8, radius=0.04)
    add_fit_picture(s10, ASSETS / "segmentation-ui.jpg", 0.67, 1.87, 6.01, 3.56)

    add_rounded_card(s10, 7.00, 1.75, 5.78, 3.80, C_LIGHT_CARD, border_rgb=C_CYAN, border_pt=1.8, radius=0.04)
    add_fit_picture(s10, ASSETS / "fig_rfm_results.png", 7.12, 1.87, 5.54, 3.56)

    # Pareto callout bar
    add_rounded_card(s10, 0.55, 5.72, 12.23, 1.12, RGBColor(30, 20, 62), border_rgb=C_AMBER, border_pt=1.8, radius=0.10)
    add_pill(s10, 0.78, 5.98, 2.15, 0.56, "KEY PARETO FINDING", C_AMBER, C_INK, font_pt=10.5)
    add_text(s10, 3.12, 5.84, 9.45, 0.88,
             "10 VIP Customers (only 15.38% of accounts) generate $1,027,884.95 — 43.78% of total revenue!\n"
             "Meanwhile 18 At-Risk ($211.1K) and 11 Lost ($207.9K) buyers highlight immediate win-back campaign targets.",
             size=12.5, bold=True, color=C_WHITE)

    # ==================== SLIDE 11: ANOMALY DETECTION (LIGHT) ====================
    s11 = prs.slides.add_slide(blank)
    add_slide_chrome(s11, False, "Surveillance & Alerts", "Isolation Forest & Z-Score Anomaly Detection",
                     "Automatically pinpoints abnormal daily revenue spikes and fulfillment drops in 286 ms.", 11, C_CYAN)

    add_rounded_card(s11, 0.55, 1.75, 7.45, 5.05, C_LIGHT_CARD, border_rgb=C_CYAN, border_pt=1.8, radius=0.04)
    add_fit_picture(s11, ASSETS / "fig13_anomaly_results.png", 0.68, 1.90, 7.19, 4.75)

    anom_cards = [
        ("9 Flagged Days", "Detected automatically across the 180-day demo series at 5% contamination threshold.", C_ROSE),
        ("Dual Verification", "Combines unsupervised Isolation Forest trees with Z-score > 2.5 and 1.5x IQR bounds.", C_INDIGO),
        ("Configurable Sensitivity", "Analysts toggle 3%, 5%, or 10% sensitivity live to inspect High & Medium severity events.", C_EMERALD),
    ]
    for i, (ah, ab, col) in enumerate(anom_cards):
        ay = 1.75 + i * 1.74
        add_rounded_card(s11, 8.22, ay, 4.56, 1.55, C_LIGHT_CARD, border_rgb=col, border_pt=1.8, radius=0.10)
        add_pill(s11, 8.42, ay + 0.16, 2.30, 0.30, ah.upper(), col, C_WHITE, font_pt=9.5)
        add_text(s11, 8.42, ay + 0.58, 4.16, 0.85, ab, size=12, color=C_MUTED_DARK)

    # ==================== SLIDE 12: ASK INSIGHTAI & PDF EXPORT (DARK) ====================
    s12 = prs.slides.add_slide(blank)
    add_slide_chrome(s12, True, "Conversational BI & PDF", "Zero-Hallucination Ask InsightAI & Executive PDFs",
                     "Pandas-grounded Q&A + one-click boardroom PDF briefings generated via ReportLab and Matplotlib.", 12, C_PURPLE)

    add_rounded_card(s12, 0.55, 1.75, 5.85, 2.45, C_DARK_CARD, border_rgb=C_VIOLET, border_pt=1.6, radius=0.08)
    add_pill(s12, 0.78, 1.92, 2.65, 0.30, "ASK INSIGHTAI (494.6 MS)", C_VIOLET, C_WHITE, font_pt=9.5)
    add_text(s12, 0.78, 2.32, 5.40, 1.75,
             "• Pre-computes verified Pandas summaries before natural-language output\n"
             "• Sample Query: \"Top revenue product?\" -> Enterprise CRM Pro ($608,065.18 / 190 orders)\n"
             "• Returns structured chart JSON alongside executive narrative",
             size=12, color=C_MUTED_LIGHT)

    add_rounded_card(s12, 0.55, 4.38, 5.85, 2.45, C_DARK_CARD, border_rgb=C_EMERALD, border_pt=1.6, radius=0.08)
    add_pill(s12, 0.78, 4.55, 2.85, 0.30, "ONE-CLICK PDF BRIEFING", C_EMERALD, C_WHITE, font_pt=9.5)
    add_text(s12, 0.78, 4.95, 5.40, 1.75,
             "• ReportLab + Matplotlib compile high-DPI revenue & product charts in memory\n"
             "• Includes KPI grids, AI recommendations & product benchmarks\n"
             "• Stored safely in PostgreSQL reports table & streamed via /download",
             size=12, color=C_MUTED_LIGHT)

    add_rounded_card(s12, 6.62, 1.75, 6.16, 5.08, C_LIGHT_CARD, border_rgb=C_CYAN, border_pt=1.8, radius=0.04)
    add_fit_picture(s12, ASSETS / "fig4b_sequence_chat_pdf.png", 6.76, 1.90, 5.88, 4.78)

    # ==================== SLIDE 13: QA, CLOUD DEPLOY & LIVE LINKS (LIGHT) ====================
    s13 = prs.slides.add_slide(blank)
    add_slide_chrome(s13, False, "QA & Cloud Deployment", "Verified Quality Gates, DevOps & Live URLs",
                     "Production-hardened stack tested with Pytest & Vitest, containerized via Docker, live on Vercel & Render.", 13, C_EMERALD)

    add_rounded_card(s13, 0.55, 1.75, 7.05, 5.05, C_LIGHT_CARD, border_rgb=C_INDIGO, border_pt=1.6, radius=0.04)
    add_fit_picture(s13, ASSETS / "fig_ci_deploy.png", 0.68, 1.90, 6.79, 4.75)

    qa_badges = [
        ("7 / 7", "Backend Pytest", C_EMERALD),
        ("4 / 4", "Frontend Vitest", C_INDIGO),
        ("0 Errors", "Ruff & TypeScript", C_PURPLE),
        ("HTTP 200", "Vercel + Render Live", C_CYAN),
    ]
    for i, (bv, bl, col) in enumerate(qa_badges):
        bx = 7.85 + (i % 2) * 2.52
        by = 1.75 + (i // 2) * 1.15
        add_rounded_card(s13, bx, by, 2.38, 1.00, C_LIGHT_CARD, border_rgb=col, border_pt=1.8, radius=0.12)
        add_text(s13, bx + 0.14, by + 0.10, 2.10, 0.44, bv, size=20, bold=True, color=col)
        add_text(s13, bx + 0.14, by + 0.58, 2.10, 0.30, bl, size=10.5, bold=True, color=C_MUTED_DARK)

    add_rounded_card(s13, 7.85, 4.10, 4.93, 2.70, RGBColor(15, 23, 42), border_rgb=C_VIOLET, border_pt=1.8, radius=0.08)
    add_pill(s13, 8.08, 4.28, 2.25, 0.30, "LIVE PRODUCTION LINKS", C_VIOLET, C_WHITE, font_pt=9.5)
    add_text(s13, 8.08, 4.70, 4.55, 1.95,
             "Web App (Vercel):\nhttps://insight-ai-opal-five.vercel.app\n\n"
             "API Docs (Render):\nhttps://insightai-backend-xcbq.onrender.com/docs\n\n"
             "GitHub Repo:  https://github.com/hiral1609/InsightAI",
             size=10.8, bold=True, color=C_SKY)

    # ==================== SLIDE 14: CONCLUSION, ROADMAP & THANK YOU (DARK) ====================
    s14 = prs.slides.add_slide(blank)
    add_slide_chrome(s14, True, "Conclusion & Demo", "Conclusion, Future Scope & Live Walkthrough",
                     "Empowering modern businesses with accessible, hallucination-free predictive decision intelligence.", 14, C_VIOLET)

    roadmap = [
        ("Live Data Connectors", "Direct OAuth integrations for Shopify, Stripe, WooCommerce & Google Sheets.", C_PURPLE),
        ("Scheduled Digests", "Weekly Celery Beat jobs dispatching executive PDFs to email & Slack.", C_CYAN),
        ("Prophet & Holidays", "Incorporating promotional flags & multi-quarter seasonal regressors.", C_EMERALD),
        ("Team RBAC Workspaces", "Shared company roles (Viewer / Editor / Admin) with audit trails.", C_AMBER),
    ]
    for i, (rh, rb, col) in enumerate(roadmap):
        rx = 0.55 + i * 3.12
        add_rounded_card(s14, rx, 1.75, 2.92, 1.80, C_DARK_CARD, border_rgb=col, border_pt=1.6, radius=0.10)
        add_pill(s14, rx + 0.18, 1.92, 0.90, 0.26, f"PHASE {i+1}", col, C_WHITE, font_pt=8.5)
        add_text(s14, rx + 0.18, 2.26, 2.56, 0.36, rh, size=14, bold=True, color=C_WHITE)
        add_text(s14, rx + 0.18, 2.66, 2.56, 0.78, rb, size=10.5, color=C_MUTED_LIGHT)

    add_rounded_card(s14, 0.55, 3.85, 12.23, 2.95, C_DARK_CARD2, border_rgb=C_VIOLET, border_pt=2.2, radius=0.06)
    add_text(s14, 0.85, 4.18, 11.63, 0.85, "Thank You! Ready for Live Demo & Questions",
             size=34, bold=True, color=C_WHITE, align=PP_ALIGN.CENTER)
    add_text(s14, 0.85, 5.10, 11.63, 0.45,
             "Try 1-Click Demo Workspace Live ->  https://insight-ai-opal-five.vercel.app",
             size=16, bold=True, color=C_SKY, align=PP_ALIGN.CENTER)
    add_pill(s14, 2.95, 5.80, 7.43, 0.44,
             "Arham Mehta  •  Divyanshu Patil  •  Hariom Patidar  •  Hiral Shah   |   AITR Indore",
             C_PURPLE, C_WHITE, font_pt=11.5)

    prs.save(str(OUT_PPT))
    print("Generated Showcase PPTX:", OUT_PPT, "| Slides:", len(prs.slides))


if __name__ == "__main__":
    build_showcase()
