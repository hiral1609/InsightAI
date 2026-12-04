from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    BaseDocTemplate, Frame, HRFlowable, Image, NextPageTemplate, PageBreak, PageTemplate,
    Paragraph, Spacer, Table, TableStyle,
)
from reportlab.platypus.tableofcontents import TableOfContents

from report_data import ABBREVIATIONS
from report_ch1_4 import append_ch1_4
from report_ch5_8 import append_ch5_8

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "report_assets"
OUT_PDF = ROOT / "InsightAI_Project_Report.pdf"

ROMAN_MAP = [
    (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
    (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
    (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
]


def to_roman(n: int) -> str:
    res = []
    for val, sym in ROMAN_MAP:
        while n >= val:
            res.append(sym)
            n -= val
    return "".join(res)


class InsightReportDoc(BaseDocTemplate):
    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph):
            style_name = flowable.style.name
            text = flowable.getPlainText()
            if style_name in ("ChapterTitle", "FrontHeading"):
                self.notify("TOCEntry", (0, text, self.page))
            elif style_name == "SectionHeading":
                self.notify("TOCEntry", (1, text, self.page))


def _draw_cover(canvas, doc):
    pass


def _draw_front_page(canvas, doc):
    canvas.saveState()
    canvas.setFont("Times-Roman", 10.5)
    canvas.setFillColor(colors.black)
    canvas.drawRightString(A4[0] - 1.0 * inch, 0.55 * inch, to_roman(doc.page))
    canvas.restoreState()


def _draw_body_page(canvas, doc):
    canvas.saveState()
    canvas.setFont("Times-Roman", 9.5)
    canvas.setFillColor(colors.black)
    canvas.drawString(1.5 * inch, A4[1] - 0.58 * inch, "InsightAI – AI-Powered Business Intelligence Platform")
    canvas.line(1.5 * inch, A4[1] - 0.65 * inch, A4[0] - 1.0 * inch, A4[1] - 0.65 * inch)
    canvas.setFont("Times-Roman", 10.5)
    canvas.drawRightString(A4[0] - 1.0 * inch, 0.55 * inch, f"Page {doc.page}")
    canvas.restoreState()


def build_styles():
    base = getSampleStyleSheet()
    return {
        "CoverTitle": ParagraphStyle("CoverTitle", parent=base["Normal"], fontName="Times-Bold", fontSize=20, leading=26, alignment=TA_CENTER, textColor=colors.black, spaceAfter=12),
        "CoverSub": ParagraphStyle("CoverSub", parent=base["Normal"], fontName="Times-Roman", fontSize=12.5, leading=18.5, alignment=TA_CENTER, textColor=colors.black, spaceAfter=8),
        "CoverBold": ParagraphStyle("CoverBold", parent=base["Normal"], fontName="Times-Bold", fontSize=13, leading=18, alignment=TA_CENTER, textColor=colors.black, spaceAfter=8),
        "FrontHeading": ParagraphStyle("FrontHeading", parent=base["Heading1"], fontName="Times-Bold", fontSize=16, leading=22, alignment=TA_CENTER, textColor=colors.black, spaceBefore=4, spaceAfter=14),
        # Official Acropolis Rule: Main Chapter Heading = 16pt Capital & Bold, black
        "ChapterTitle": ParagraphStyle("ChapterTitle", parent=base["Heading1"], fontName="Times-Bold", fontSize=16, leading=22, alignment=TA_LEFT, textColor=colors.black, spaceBefore=4, spaceAfter=12),
        # Official Acropolis Rule: Sub Heading = 14pt Case Sensitive & Bold, black
        "SectionHeading": ParagraphStyle("SectionHeading", parent=base["Heading2"], fontName="Times-Bold", fontSize=14, leading=20, alignment=TA_LEFT, textColor=colors.black, spaceBefore=12, spaceAfter=6),
        "SubHeading": ParagraphStyle("SubHeading", parent=base["Heading3"], fontName="Times-Bold", fontSize=13, leading=18, alignment=TA_LEFT, textColor=colors.black, spaceBefore=9, spaceAfter=4),
        # Official Acropolis Rule: Description = 12pt Times New Roman, 1.5 line spacing (18pt), 2 para spacing (~12pt), Justified, black
        "Body": ParagraphStyle("Body", parent=base["Normal"], fontName="Times-Roman", fontSize=12, leading=18, alignment=TA_JUSTIFY, textColor=colors.black, spaceAfter=12),
        "AbstractBody": ParagraphStyle("AbstractBody", parent=base["Normal"], fontName="Times-Roman", fontSize=12, leading=18, alignment=TA_JUSTIFY, textColor=colors.black, spaceAfter=12),
        "Bullet": ParagraphStyle("Bullet", parent=base["Normal"], fontName="Times-Roman", fontSize=12, leading=18, alignment=TA_JUSTIFY, textColor=colors.black, leftIndent=20, firstLineIndent=-10, spaceAfter=8),
        "RefItem": ParagraphStyle("RefItem", parent=base["Normal"], fontName="Times-Roman", fontSize=11.5, leading=14.2, alignment=TA_LEFT, textColor=colors.black, leftIndent=24, firstLineIndent=-24, spaceAfter=6),
        "IndexGroup": ParagraphStyle("IndexGroup", parent=base["Normal"], fontName="Times-Bold", fontSize=11.5, leading=15.5, textColor=colors.black, spaceBefore=6, spaceAfter=2),
        "IndexItem": ParagraphStyle("IndexItem", parent=base["Normal"], fontName="Times-Roman", fontSize=10.8, leading=14.5, textColor=colors.black, leftIndent=16, spaceAfter=2.5),
        # Figure Caption: Below figure, center-justified, "Fig. X. ..."
        "Caption": ParagraphStyle("Caption", parent=base["Normal"], fontName="Times-Bold", fontSize=11, leading=15, alignment=TA_CENTER, textColor=colors.black, spaceBefore=4, spaceAfter=12),
        # Table Caption: Above table, center-justified, CAPITALIZED, Roman numeral
        "TableLabel": ParagraphStyle("TableLabel", parent=base["Normal"], fontName="Times-Bold", fontSize=11.5, leading=15, alignment=TA_CENTER, textColor=colors.black, spaceBefore=10, spaceAfter=5),
        "RightBlock": ParagraphStyle("RightBlock", parent=base["Normal"], fontName="Times-Roman", fontSize=12, leading=18, alignment=TA_RIGHT, textColor=colors.black),
        "LeftBlock": ParagraphStyle("LeftBlock", parent=base["Normal"], fontName="Times-Roman", fontSize=12, leading=18, alignment=TA_LEFT, textColor=colors.black),
        "Cell": ParagraphStyle("Cell", parent=base["Normal"], fontName="Times-Roman", fontSize=10, leading=13.5, alignment=TA_LEFT, textColor=colors.black),
        "CellBold": ParagraphStyle("CellBold", parent=base["Normal"], fontName="Times-Bold", fontSize=10.2, leading=13.5, alignment=TA_CENTER, textColor=colors.black),
    }


def make_table(rows, col_widths, styles, pad_y=5.5):
    formatted = []
    for r_idx, row in enumerate(rows):
        st = styles["CellBold"] if r_idx == 0 else styles["Cell"]
        formatted.append([Paragraph(str(cell).replace("&", "&amp;"), st) for cell in row])
    tbl = Table(formatted, colWidths=col_widths, repeatRows=1)
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#F1F5F9")),
        ("TEXTCOLOR", (0, 0), (-1, -1), colors.black),
        ("GRID", (0, 0), (-1, -1), 0.75, colors.black),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), pad_y),
        ("BOTTOMPADDING", (0, 0), (-1, -1), pad_y),
    ]))
    return tbl


def _add_grouped_index(story, groups, styles, item_space=3.0):
    for g_idx, (heading, items) in enumerate(groups):
        story.append(Paragraph(heading, styles["IndexGroup"]))
        story.append(HRFlowable(width="100%", thickness=0.6, color=colors.black, spaceBefore=1, spaceAfter=4))
        for item in items:
            story.append(Paragraph(item, styles["IndexItem"]))
            if item_space > 0:
                story.append(Spacer(1, item_space))
        if g_idx < len(groups) - 1:
            story.append(Spacer(1, 3))


def build_report():
    styles = build_styles()
    # Strict Acropolis Project Report Margins: Left 1.5", Right/Top/Bottom 1.0" (printable width = 5.77 in)
    doc = InsightReportDoc(
        str(OUT_PDF),
        pagesize=A4,
        leftMargin=1.5 * inch,
        rightMargin=1.0 * inch,
        topMargin=1.0 * inch,
        bottomMargin=1.0 * inch,
    )
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="main")
    doc.addPageTemplates([
        PageTemplate(id="Cover", frames=[frame], onPage=_draw_cover),
        PageTemplate(id="Front", frames=[frame], onPage=_draw_front_page),
        PageTemplate(id="Body", frames=[frame], onPage=_draw_body_page),
    ])

    story = []
    # ==================== PAGE I: COVER PAGE ====================
    story.append(Spacer(1, 0.20 * inch))
    story.append(Paragraph("InsightAI – AI-Powered Business Intelligence Platform", styles["CoverTitle"]))
    story.append(Spacer(1, 0.14 * inch))
    logo_p1 = ASSETS / "acropolis_logo_p1.png"
    if logo_p1.exists():
        im1 = Image(str(logo_p1), width=2.85 * inch, height=0.90 * inch, kind="proportional")
        im1.hAlign = "CENTER"
        story.append(im1)
    story.append(Spacer(1, 0.16 * inch))
    story.append(Paragraph("A<br/>Project Report", styles["CoverSub"]))
    story.append(Paragraph("Submitted in partial fulfillment of the requirement for the award of degree of", styles["CoverSub"]))
    story.append(Paragraph("<b>Bachelor of Technology</b><br/>In<br/><b>Information Technology</b>", styles["CoverSub"]))
    story.append(Spacer(1, 0.18 * inch))
    story.append(Paragraph("Submitted to<br/><b>RAJIV GANDHI PROUDYOGIKI VISHWAVIDYALAYA,<br/>BHOPAL (M.P.)</b>", styles["CoverSub"]))
    story.append(Spacer(1, 0.38 * inch))

    meta_tbl = Table(
        [[
            Paragraph("<b>Guided By</b><br/>Prof. Ankita Agrawal<br/>Department of Information Technology", styles["LeftBlock"]),
            Paragraph(
                "<b>Submitted By</b><br/>"
                "Arham Mehta (0827IT231031)<br/>"
                "Divyanshu Patil (0827IT231044)<br/>"
                "Hariom Patidar (0827IT231049)<br/>"
                "Hiral Shah (0827IT231056)",
                styles["RightBlock"],
            ),
        ]],
        colWidths=[2.77 * inch, 3.00 * inch],
    )
    meta_tbl.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP")]))
    story.append(meta_tbl)
    story.append(Spacer(1, 0.50 * inch))
    story.append(Paragraph(
        "<b>DEPARTMENT OF INFORMATION TECHNOLOGY</b><br/>"
        "<b>ACROPOLIS INSTITUTE OF TECHNOLOGY AND RESEARCH,</b><br/>"
        "<b>INDORE (M.P.) 453771</b><br/>"
        "<b>2026-2027</b>",
        styles["CoverSub"],
    ))

    # ==================== PAGE II: DECLARATION ====================
    story.append(NextPageTemplate("Front"))
    story.append(PageBreak())
    story.append(Paragraph("Declaration", styles["FrontHeading"]))
    story.append(Paragraph(
        "We hereby declare that the work, which is being presented in the project entitled "
        "<b>InsightAI – AI-Powered Business Intelligence Platform</b> in partial fulfillment of the "
        "requirement for the award of the degree of <b>Bachelor of Technology</b>, submitted in the "
        "Department of Information Technology at <b>Acropolis Institute of Technology and Research, Indore</b>, "
        "is an authentic record of our own work carried out under the supervision of "
        "<b>Prof. Ankita Agrawal</b>. We have not submitted the matter embodied in this report for "
        "the award of any other degree.",
        styles["Body"],
    ))
    story.append(Spacer(1, 0.45 * inch))
    story.append(Paragraph("Arham Mehta (0827IT231031)<br/>Divyanshu Patil (0827IT231044)<br/>Hariom Patidar (0827IT231049)<br/>Hiral Shah (0827IT231056)", styles["RightBlock"]))
    story.append(Spacer(1, 0.8 * inch))
    story.append(Paragraph("Prof. Ankita Agrawal<br/><b>Supervisor</b>", styles["RightBlock"]))

    # ==================== PAGE III: PROJECT APPROVAL FORM ====================
    story.append(PageBreak())
    story.append(Paragraph("Project Approval Form", styles["FrontHeading"]))
    story.append(Paragraph(
        "I hereby recommend that the project <b>InsightAI – AI-Powered Business Intelligence Platform</b> "
        "prepared under my supervision by <b>Arham Mehta (0827IT231031), Divyanshu Patil (0827IT231044), "
        "Hariom Patidar (0827IT231049), and Hiral Shah (0827IT231056)</b> be accepted in partial "
        "fulfillment of the requirement for the degree of Bachelor of Technology in Information Technology.",
        styles["Body"],
    ))
    story.append(Spacer(1, 0.55 * inch))
    story.append(Paragraph("Prof. Ankita Agrawal<br/><b>Supervisor</b>", styles["RightBlock"]))
    story.append(Spacer(1, 0.45 * inch))
    story.append(Paragraph("Recommendation concurred in 2026-2027", styles["LeftBlock"]))
    story.append(Spacer(1, 0.55 * inch))
    story.append(Paragraph("____________________________<br/><b>Project Incharge</b>", styles["LeftBlock"]))
    story.append(Spacer(1, 0.55 * inch))
    story.append(Paragraph("Prof. Deepak Singh Chouhan<br/><b>Project Coordinator</b>", styles["LeftBlock"]))

    # ==================== PAGE IV: CERTIFICATE ====================
    story.append(PageBreak())
    story.append(Paragraph("Acropolis Institute of Technology and Research<br/>Department of Information Technology", styles["CoverBold"]))
    story.append(Spacer(1, 0.12 * inch))
    logo_p4 = ASSETS / "acropolis_logo_p4.png"
    if logo_p4.exists():
        im4 = Image(str(logo_p4), width=3.15 * inch, height=0.95 * inch, kind="proportional")
        im4.hAlign = "CENTER"
        story.append(im4)
    story.append(Spacer(1, 0.1 * inch))
    story.append(Paragraph("Certificate", styles["FrontHeading"]))
    story.append(Paragraph(
        "The project work entitled <b>InsightAI – AI-Powered Business Intelligence Platform</b> submitted by "
        "<b>Arham Mehta (0827IT231031), Divyanshu Patil (0827IT231044), Hariom Patidar (0827IT231049), and "
        "Hiral Shah (0827IT231056)</b> is approved as partial fulfillment for the award of the degree of "
        "<b>Bachelor of Technology in Information Technology</b> by <b>Rajiv Gandhi Proudyogiki Vishwavidyalaya, "
        "Bhopal (M.P.)</b>.",
        styles["Body"],
    ))
    story.append(Spacer(1, 0.9 * inch))
    exam_tbl = Table(
        [[
            Paragraph("<b>Internal Examiner</b><br/><br/>Name: Prof. Ankita Agrawal<br/>Date: ..../..../202...", styles["LeftBlock"]),
            Paragraph("<b>External Examiner</b><br/><br/>Name: Mr. Naman Jagtap<br/>Date: ..../..../202...", styles["LeftBlock"]),
        ]],
        colWidths=[2.88 * inch, 2.89 * inch],
    )
    story.append(exam_tbl)

    # ==================== PAGE V: ACKNOWLEDGEMENT ====================
    story.append(PageBreak())
    story.append(Paragraph("Acknowledgement", styles["FrontHeading"]))
    for ack in [
        "We take this opportunity to thank everyone who provided valuable guidance, encouragement, and support throughout the successful development of our major project, <b>InsightAI – AI-Powered Business Intelligence Platform</b>.",
        "First and foremost, we express our heartfelt gratitude to our Supervisor and Internal Guide, <b>Prof. Ankita Agrawal</b>, Department of Information Technology, and our External Guide, <b>Mr. Naman Jagtap</b>, whose patient mentorship, technical insights, and continuous reviews shaped both our architecture and machine learning implementation.",
        "We are deeply grateful to <b>Prof. Deepak Singh Chouhan</b>, Project Coordinator, <b>Prof. (Dr.) Prashant Lakkadwala</b>, Head of Department, Information Technology, and <b>Dr. S.C. Sharma</b>, Director, Acropolis Institute of Technology and Research, Indore, for providing computing infrastructure and academic guidance.",
        "Finally, we thank the faculty members, staff of the Department of Information Technology, and our parents for their unwavering support.",
    ]:
        story.append(Paragraph(ack, styles["Body"]))
    story.append(Spacer(1, 0.3 * inch))
    story.append(Paragraph("Arham Mehta (0827IT231031)<br/>Divyanshu Patil (0827IT231044)<br/>Hariom Patidar (0827IT231049)<br/>Hiral Shah (0827IT231056)", styles["RightBlock"]))

    # ==================== PAGE VI: ABSTRACT (300-350 WORDS + 5 QUESTIONS + KEYWORDS) ====================
    story.append(PageBreak())
    story.append(Paragraph("Abstract", styles["FrontHeading"]))
    for ab in [
        "Small and mid-sized enterprises accumulate substantial volumes of transactional sales, customer, and product logs inside raw CSV and Microsoft Excel workbooks, yet lack affordable analytics software that transforms inconsistent spreadsheets into predictive business decisions without dedicated data engineering teams or costly proprietary BI licenses. Existing spreadsheet workflows fail under malformed dates and duplicate rows, while ungrounded generative AI interfaces frequently hallucinate fabricated revenue totals.",
        "To solve this challenge, <b>InsightAI – AI-Powered Business Intelligence Platform</b> was designed and implemented as an encrypted, multi-tenant full-stack web platform combining <b>React 18, TypeScript, Tailwind CSS, and Recharts</b> on the frontend with <b>Python FastAPI, SQLAlchemy 2.0, PostgreSQL 16, Pandas, Scikit-learn, XGBoost, and ReportLab</b> on the backend. Upon file upload or one-click launch of a 1,503-row Superstore workspace, the system performs automated data hygiene, infers nine semantic business column roles, computes six filterable executive KPIs, forecasts 7-, 30-, and 90-day revenue across competing time-series models (Linear Regression, Random Forest, XGBoost) with 90% prediction intervals, segments buyers using standardized K-Means RFM clustering, flags anomalous revenue events via hybrid Isolation Forest and Z-score scoring, grounds <i>Ask InsightAI</i> responses strictly in verified Pandas context, and exports automated PDF reports.",
        "Experimental benchmarking demonstrates rapid cleaning (225 degraded rows restored to 99.11% completeness in 11.7 ms; 1,503 demo rows processed in 23.8 ms), interactive KPI evaluation (65.0 ms), accurate forecasting (Random Forest MAE $5,315.46; Linear Regression MAPE 35.85%), hybrid detection of 9 revenue anomaly days in 286.0 ms, and clear Pareto segmentation revealing that 15.38% VIP accounts generate 43.78% ($1,027,884.95) of $2.35M revenue at a 52.09% profit margin, verified across 7/7 Pytest and 4/4 Vitest automated suites deployed on Vercel and Render. By unifying automated schema mapping, multi-track machine learning inference, and deterministic natural-language grounding in a deployable open-source architecture, this work democratizes trustworthy predictive intelligence for growing enterprises at zero proprietary licensing cost.",
        "<b>Keywords:</b> Business Intelligence, Automated Data Cleaning, Sales Forecasting (XGBoost), Customer RFM Segmentation, Anomaly Detection, Grounded Conversational Analytics.",
    ]:
        story.append(Paragraph(ab, styles["AbstractBody"]))

    # ==================== PAGES VII-VIII: TABLE OF CONTENTS ====================
    story.append(PageBreak())
    story.append(Paragraph("Table of Contents", styles["FrontHeading"]))
    toc = TableOfContents()
    toc.dotsMinLevel = 0
    toc.levelStyles = [
        ParagraphStyle(fontName="Times-Bold", fontSize=9.2, name="TOCHeading1", leftIndent=0, firstLineIndent=0, spaceBefore=1.0, spaceAfter=0.2, leading=10.4, textColor=colors.black),
        ParagraphStyle(fontName="Times-Roman", fontSize=8.6, name="TOCHeading2", leftIndent=16, firstLineIndent=0, spaceBefore=0.0, spaceAfter=0.0, leading=9.7, textColor=colors.black),
    ]
    story.append(toc)

    # ==================== PAGE IX: LIST OF FIGURES ====================
    story.append(PageBreak())
    story.append(Paragraph("List of Figures", styles["FrontHeading"]))
    figure_groups = [
        ("Chapter 2 — Requirements &amp; Planning", [
            "Fig. 1. Project Planning &amp; Iterative Delivery Gantt Chart (InsightAI)",
            "Fig. 2. UML Use Case Diagram of InsightAI Platform",
        ]),
        ("Chapter 3 — System Design &amp; Architecture", [
            "Fig. 3. Four-Tier Technical Architecture Diagram of InsightAI",
            "Fig. 4. UML Sequence Diagram: Dataset Upload, Cleaning &amp; ML Pipeline",
            "Fig. 5. Context-Level Data Flow Diagram (Level 0 DFD) of InsightAI",
            "Fig. 6. Detailed Data Flow Diagram (Level 1 DFD) of InsightAI",
            "Fig. 7. Chen Entity-Relationship (E-R) Diagram of InsightAI Database Schema",
            "Fig. 8. UML Class &amp; Service Module Diagram of InsightAI Backend",
            "Fig. 9. DevOps CI/CD &amp; Production Cloud / Local Deployment Architecture",
        ]),
        ("Chapter 4 — Methodology / Model Development", [
            "Fig. 10. Machine Learning Feature Engineering &amp; Multi-Track Inference Pipeline",
        ]),
        ("Chapter 6 — Results, Analysis &amp; Discussion", [
            "Fig. 11. 30-Day Sales Forecast with 90% Prediction Intervals (Demo Dataset)",
            "Fig. 12. Customer RFM Segment Revenue Contribution &amp; Cohort Distribution",
            "Fig. 13. Revenue Anomaly Detection Timeline (Isolation Forest &amp; Z-Score)",
            "Fig. 14. UI Snapshot: Public Landing Page &amp; Hero Analytics Showcase",
            "Fig. 15. UI Snapshot: Split-Screen Authentication &amp; 1-Click Demo Access",
            "Fig. 16. UI Snapshot: Executive Analytics Dashboard ($2.35M Revenue, 52.09% Margin)",
            "Fig. 17. UI Snapshot: RFM Customer Segmentation &amp; K-Means Scatter Plot",
        ]),
    ]
    _add_grouped_index(story, figure_groups, styles, item_space=2.5)

    # ==================== PAGE X: LIST OF TABLES ====================
    story.append(PageBreak())
    story.append(Paragraph("List of Tables", styles["FrontHeading"]))
    table_groups = [
        ("Front Matter &amp; Chapter 1", [
            "Abbreviations Table — Technical Acronyms Used Across Chapters",
            "TABLE I. LITERATURE SURVEY &amp; PLATFORM COMPARISON",
        ]),
        ("Chapter 2 — Requirements &amp; Planning", [
            "TABLE II. FUNCTIONAL REQUIREMENTS MATRIX (FR1–FR15)",
            "TABLE III. NON-FUNCTIONAL REQUIREMENTS SPECIFICATION (NFR1–NFR6)",
            "TABLE IV. TECHNOLOGY STACK SELECTION JUSTIFICATION",
            "TABLE V. RISK ANALYSIS &amp; MITIGATION PLAN",
            "TABLE VI. COMPREHENSIVE USE-CASE DESCRIPTIONS (UC-01–UC-07)",
        ]),
        ("Chapter 3 — System Design &amp; Architecture", [
            "TABLE VII. NORMALIZED POSTGRESQL DATABASE SCHEMA SPECIFICATION",
            "TABLE VIII. CORE RESTFUL API ENDPOINT CONTRACT SPECIFICATION",
        ]),
        ("Chapters 4 &amp; 5 — Methodology, Implementation &amp; Testing", [
            "TABLE IX. BENCHMARK DATASET DESCRIPTIONS &amp; QUALITY PROFILES",
            "TABLE X. UNIT TEST CASES SPECIFICATION (UTC-001–UTC-008)",
            "TABLE XI. INTEGRATION TEST CASES SPECIFICATION (ITC-001–ITC-008)",
        ]),
        ("Chapters 6 &amp; 7 — Results &amp; Deployment", [
            "TABLE XII. OBSERVED EXECUTION LATENCY BENCHMARKS",
            "TABLE XIII. MULTI-MODEL FORECASTING ACCURACY COMPARISON",
            "TABLE XIV. QUANTITATIVE RFM SEGMENTATION OUTPUT (N = 65)",
            "TABLE XV. HARDWARE REQUIREMENTS (DEVELOPMENT &amp; END-USER)",
            "TABLE XVI. SOFTWARE STACK &amp; LIBRARY SPECIFICATION",
            "TABLE XVII. RUNTIME ENVIRONMENT &amp; CONFIGURATION VARIABLES",
        ]),
        ("Appendices A–E", [
            "TABLE XVIII. PROJECT TEAM &amp; GUIDE ALLOCATION SUMMARY",
            "TABLE XIX. GUIDE INTERACTION MENTOR LOG BOOK",
            "TABLE XX. END-USER &amp; DOCKER DEPLOYMENT MANUAL",
            "TABLE XXI. VERIFIED GITHUB COMMIT &amp; VERSION HISTORY",
        ]),
    ]
    _add_grouped_index(story, table_groups, styles, item_space=1.5)

    # ==================== PAGE XI: ABBREVIATIONS ====================
    story.append(PageBreak())
    story.append(Paragraph("Abbreviations", styles["FrontHeading"]))
    story.append(make_table(ABBREVIATIONS, [1.7 * inch, 4.07 * inch], styles, pad_y=3.0))

    append_ch1_4(story, styles, make_table, NextPageTemplate)
    append_ch5_8(story, styles, make_table)
    doc.multiBuild(story)
    print("Generated official 8-chapter report:", OUT_PDF)


if __name__ == "__main__":
    build_report()
