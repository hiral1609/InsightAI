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
from report_ch1 import append_ch1
from report_ch2_3 import append_ch2_3
from report_sections_p2 import append_part2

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
    canvas.drawRightString(A4[0] - 0.9 * inch, 0.55 * inch, to_roman(doc.page))
    canvas.restoreState()


def _draw_body_page(canvas, doc):
    canvas.saveState()
    canvas.setFont("Times-Roman", 9.5)
    canvas.setFillColor(colors.HexColor("#475569"))
    canvas.drawString(0.9 * inch, A4[1] - 0.55 * inch, "InsightAI – AI-Powered Business Intelligence Platform")
    canvas.line(0.9 * inch, A4[1] - 0.62 * inch, A4[0] - 0.9 * inch, A4[1] - 0.62 * inch)
    canvas.setFillColor(colors.black)
    canvas.setFont("Times-Roman", 10.5)
    canvas.drawRightString(A4[0] - 0.9 * inch, 0.55 * inch, f"Page {doc.page}")
    canvas.restoreState()


def build_styles():
    base = getSampleStyleSheet()
    return {
        "CoverTitle": ParagraphStyle("CoverTitle", parent=base["Normal"], fontName="Times-Bold", fontSize=21, leading=28, alignment=TA_CENTER, spaceAfter=12),
        "CoverSub": ParagraphStyle("CoverSub", parent=base["Normal"], fontName="Times-Roman", fontSize=12.5, leading=19, alignment=TA_CENTER, spaceAfter=8),
        "CoverBold": ParagraphStyle("CoverBold", parent=base["Normal"], fontName="Times-Bold", fontSize=13, leading=18, alignment=TA_CENTER, spaceAfter=8),
        "FrontHeading": ParagraphStyle("FrontHeading", parent=base["Heading1"], fontName="Times-Bold", fontSize=17, leading=24, alignment=TA_CENTER, spaceBefore=4, spaceAfter=14),
        "ChapterTitle": ParagraphStyle("ChapterTitle", parent=base["Heading1"], fontName="Times-Bold", fontSize=16.5, leading=23, alignment=TA_LEFT, spaceBefore=6, spaceAfter=14, textColor=colors.HexColor("#1E1B4B")),
        "SectionHeading": ParagraphStyle("SectionHeading", parent=base["Heading2"], fontName="Times-Bold", fontSize=13.5, leading=19, spaceBefore=13, spaceAfter=7, textColor=colors.HexColor("#1E293B")),
        "SubHeading": ParagraphStyle("SubHeading", parent=base["Heading3"], fontName="Times-Bold", fontSize=12, leading=17, spaceBefore=9, spaceAfter=4),
        "Body": ParagraphStyle("Body", parent=base["Normal"], fontName="Times-Roman", fontSize=12, leading=19, alignment=TA_JUSTIFY, spaceAfter=10),
        "AbstractBody": ParagraphStyle("AbstractBody", parent=base["Normal"], fontName="Times-Roman", fontSize=11.4, leading=17.6, alignment=TA_JUSTIFY, spaceAfter=8.5),
        "Bullet": ParagraphStyle("Bullet", parent=base["Normal"], fontName="Times-Roman", fontSize=11.8, leading=18.5, leftIndent=20, firstLineIndent=-10, spaceAfter=7, alignment=TA_JUSTIFY),
        "IndexGroup": ParagraphStyle("IndexGroup", parent=base["Normal"], fontName="Times-Bold", fontSize=11.5, leading=16.5, spaceBefore=9, spaceAfter=4, textColor=colors.HexColor("#1E1B4B")),
        "IndexItem": ParagraphStyle("IndexItem", parent=base["Normal"], fontName="Times-Roman", fontSize=11.0, leading=16.8, leftIndent=18, spaceAfter=4.5),
        "Caption": ParagraphStyle("Caption", parent=base["Normal"], fontName="Times-Bold", fontSize=10.5, leading=15, alignment=TA_CENTER, spaceBefore=4, spaceAfter=12),
        "TableLabel": ParagraphStyle("TableLabel", parent=base["Normal"], fontName="Times-Bold", fontSize=11, leading=15, alignment=TA_LEFT, spaceBefore=9, spaceAfter=5),
        "RightBlock": ParagraphStyle("RightBlock", parent=base["Normal"], fontName="Times-Roman", fontSize=12, leading=18, alignment=TA_RIGHT),
        "LeftBlock": ParagraphStyle("LeftBlock", parent=base["Normal"], fontName="Times-Roman", fontSize=12, leading=18, alignment=TA_LEFT),
        "Cell": ParagraphStyle("Cell", parent=base["Normal"], fontName="Times-Roman", fontSize=9.6, leading=13, alignment=TA_LEFT),
        "CellBold": ParagraphStyle("CellBold", parent=base["Normal"], fontName="Times-Bold", fontSize=9.8, leading=13, alignment=TA_LEFT, textColor=colors.white),
    }


def make_table(rows, col_widths, styles, pad_y=5.5):
    formatted = []
    for r_idx, row in enumerate(rows):
        st = styles["CellBold"] if r_idx == 0 else styles["Cell"]
        formatted.append([Paragraph(str(cell).replace("&", "&amp;"), st) for cell in row])
    tbl = Table(formatted, colWidths=col_widths, repeatRows=1)
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#312E81")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.7, colors.HexColor("#475569")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), pad_y),
        ("BOTTOMPADDING", (0, 0), (-1, -1), pad_y),
    ]))
    return tbl


def _add_grouped_index(story, groups, styles):
    for g_idx, (heading, items) in enumerate(groups):
        story.append(Paragraph(heading, styles["IndexGroup"]))
        story.append(HRFlowable(width="100%", thickness=0.6, color=colors.HexColor("#CBD5E1"), spaceBefore=1, spaceAfter=4))
        for item in items:
            story.append(Paragraph(item, styles["IndexItem"]))
        if g_idx < len(groups) - 1:
            story.append(Spacer(1, 3))


def build_report():
    styles = build_styles()
    doc = InsightReportDoc(
        str(OUT_PDF),
        pagesize=A4,
        leftMargin=0.9 * inch,
        rightMargin=0.9 * inch,
        topMargin=0.88 * inch,
        bottomMargin=0.82 * inch,
    )
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="main")
    doc.addPageTemplates([
        PageTemplate(id="Cover", frames=[frame], onPage=_draw_cover),
        PageTemplate(id="Front", frames=[frame], onPage=_draw_front_page),
        PageTemplate(id="Body", frames=[frame], onPage=_draw_body_page),
    ])

    story = []
    # ==================== PAGE I: COVER PAGE WITH ACROPOLIS LOGO ====================
    story.append(Spacer(1, 0.25 * inch))
    story.append(Paragraph("InsightAI – AI-Powered Business Intelligence Platform", styles["CoverTitle"]))
    story.append(Spacer(1, 0.18 * inch))
    logo_p1 = ASSETS / "acropolis_logo_p1.png"
    if logo_p1.exists():
        im1 = Image(str(logo_p1), width=2.9 * inch, height=0.92 * inch, kind="proportional")
        im1.hAlign = "CENTER"
        story.append(im1)
    story.append(Spacer(1, 0.18 * inch))
    story.append(Paragraph("A<br/>Project Report", styles["CoverSub"]))
    story.append(Paragraph("Submitted in partial fulfillment of the requirement for the award of degree of", styles["CoverSub"]))
    story.append(Paragraph("<b>Bachelor of Technology</b><br/>In<br/><b>Information Technology</b>", styles["CoverSub"]))
    story.append(Spacer(1, 0.22 * inch))
    story.append(Paragraph("Submitted to<br/><b>RAJIV GANDHI PROUDYOGIKI VISHWAVIDYALAYA,<br/>BHOPAL (M.P.)</b>", styles["CoverSub"]))
    story.append(Spacer(1, 0.45 * inch))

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
        colWidths=[3.1 * inch, 3.3 * inch],
    )
    meta_tbl.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP")]))
    story.append(meta_tbl)
    story.append(Spacer(1, 0.62 * inch))
    story.append(Paragraph(
        "<b>DEPARTMENT OF INFORMATION TECHNOLOGY</b><br/>"
        "<b>ACROPOLIS INSTITUTE OF TECHNOLOGY &amp; RESEARCH,</b><br/>"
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
        "Department of Information Technology at <b>Acropolis Institute of Technology &amp; Research, Indore</b>, "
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
    story.append(Spacer(1, 0.6 * inch))
    story.append(Paragraph("Prof. Ankita Agrawal<br/><b>Supervisor</b>", styles["RightBlock"]))
    story.append(Spacer(1, 0.38 * inch))
    story.append(Paragraph("<i>Recommendation concurred in 2026-2027</i>", styles["CoverSub"]))
    story.append(Spacer(1, 0.35 * inch))
    sig_tbl = Table(
        [[
            Paragraph("<br/>____________________________<br/><b>Project Incharge</b>", styles["LeftBlock"]),
            Paragraph("<br/>Prof. Deepak Singh Chouhan<br/><b>Project Coordinator</b>", styles["RightBlock"]),
        ]],
        colWidths=[3.2 * inch, 3.2 * inch],
    )
    sig_tbl.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "BOTTOM")]))
    story.append(sig_tbl)
    story.append(Spacer(1, 0.55 * inch))
    guide_tbl = Table(
        [[
            Paragraph("Prof. Ankita Agrawal<br/><b>Internal Guide</b>", styles["LeftBlock"]),
            Paragraph("Mr. Naman Jagtap<br/><b>External Guide</b>", styles["RightBlock"]),
        ]],
        colWidths=[3.2 * inch, 3.2 * inch],
    )
    guide_tbl.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP")]))
    story.append(guide_tbl)

    # ==================== PAGE IV: CERTIFICATE WITH ACROPOLIS LOGO ====================
    story.append(PageBreak())
    story.append(Paragraph("Acropolis Institute of Technology &amp; Research<br/>Department of Information Technology", styles["CoverBold"]))
    story.append(Spacer(1, 0.12 * inch))
    logo_p4 = ASSETS / "acropolis_logo_p4.png"
    if logo_p4.exists():
        im4 = Image(str(logo_p4), width=3.35 * inch, height=1.0 * inch, kind="proportional")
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
            Paragraph("<b>Internal Examiner</b><br/><br/>Name: ..........................<br/>Date: ..../..../202...", styles["LeftBlock"]),
            Paragraph("<b>External Examiner</b><br/><br/>Name: ..........................<br/>Date: ..../..../202...", styles["LeftBlock"]),
        ]],
        colWidths=[3.2 * inch, 3.2 * inch],
    )
    story.append(exam_tbl)

    # ==================== PAGE V: ACKNOWLEDGEMENT ====================
    story.append(PageBreak())
    story.append(Paragraph("Acknowledgement", styles["FrontHeading"]))
    for ack in [
        "We take this opportunity to thank everyone who provided valuable guidance, encouragement, and support throughout the successful development of our major project, <b>InsightAI – AI-Powered Business Intelligence Platform</b>.",
        "First and foremost, we express our heartfelt gratitude to our Supervisor and Internal Guide, <b>Prof. Ankita Agrawal</b>, Department of Information Technology, and our External Guide, <b>Mr. Naman Jagtap</b>, whose patient mentorship, technical insights, and continuous reviews shaped both our system architecture and machine learning implementation.",
        "We are deeply grateful to <b>Prof. Deepak Singh Chouhan</b>, Project Coordinator, <b>Prof. (Dr.) Prashant Lakkadwala</b>, Head of Department, Information Technology, and <b>Dr. S.C. Sharma</b>, Director, Acropolis Institute of Technology &amp; Research, Indore, for providing the computing infrastructure and academic environment.",
        "Finally, we extend our sincere thanks to the faculty members, laboratory staff, and our families whose unwavering encouragement made the completion and live cloud deployment of this platform possible.",
    ]:
        story.append(Paragraph(ack, styles["Body"]))
    story.append(Spacer(1, 0.3 * inch))
    story.append(Paragraph("Arham Mehta (0827IT231031)<br/>Divyanshu Patil (0827IT231044)<br/>Hariom Patidar (0827IT231049)<br/>Hiral Shah (0827IT231056)", styles["RightBlock"]))

    # ==================== PAGE VI: FULL-PAGE ABSTRACT ====================
    story.append(PageBreak())
    story.append(Paragraph("Abstract", styles["FrontHeading"]))
    for ab in [
        "Small and mid-sized enterprises generate substantial volumes of transactional sales, customer, regional, and product data stored across fragmented CSV and Microsoft Excel workbooks. Yet transforming these raw, inconsistently formatted spreadsheets into timely, predictive intelligence typically demands dedicated data engineering teams, complex Extract-Transform-Load (ETL) scripts, or expensive per-seat enterprise licensing. Furthermore, manually pasting proprietary spreadsheets into generic generative AI chatbots introduces severe numerical hallucination risks and compromises multi-tenant data governance.",
        "This project, <b>InsightAI – AI-Powered Business Intelligence Platform</b>, resolves these challenges through an integrated, full-stack decision-support web application designed for zero-setup operational analytics. Built with a responsive <b>React 18, TypeScript, Tailwind CSS, and Recharts</b> single-page application paired with a high-concurrency <b>Python FastAPI, SQLAlchemy 2.0, PostgreSQL, Celery, and Redis</b> backend, InsightAI automates the entire analytical lifecycle from raw file upload to boardroom-ready executive reporting.",
        "Upon dataset ingestion, InsightAI executes a deterministic <b>Pandas</b> and <b>NumPy</b> pipeline that sanitizes currency strings, coerces malformed dates, deduplicates transactional records, imputes missing numeric and categorical attributes, computes an objective completeness quality score, and infers semantic business roles (revenue, profit, customer, product, quantity, category, region, and timestamp) with optional manual override controls. Once normalized, the core <b>AnalyticsEngine</b> computes six live Key Performance Indicators alongside multi-dimensional time-series, product margin, geographic distribution, and period-over-period variance series filterable across date ranges, categories, and regions.",
        "To deliver forward-looking predictive capabilities, the platform embeds a unified Machine Learning suite powered by <b>Scikit-learn</b> and <b>XGBoost</b>. Users can generate 7-day, 30-day, and 90-day revenue forecasts across four interchangeable models (<b>XGBoost, Random Forest, Linear Regression, and Moving Average</b>) complete with 90% empirical residual prediction intervals, partition customer cohorts into five actionable <b>RFM (Recency, Frequency, Monetary)</b> tiers (VIP, Loyal, Potential, At-Risk, and Lost) via <b>K-Means</b> clustering, and flag abnormal revenue spikes or drops using multivariate <b>Isolation Forest</b> combined with <b>Z-score / IQR</b> envelopes.",
        "Complementing predictive charts, the conversational <b>Ask InsightAI</b> module mitigates generative hallucinations by grounding responses directly in verified DataFrame aggregations before rendering natural-language narratives and inline visual summaries. Users can export multi-section executive PDF briefings compiled dynamically with <b>ReportLab</b> and <b>Matplotlib</b>, explore an instant 1,503-row demo workspace generating $2.35M in sample revenue, and rely on production-grade reliability verified through Pytest, Vitest, Docker Compose orchestration, and live cloud deployment across <b>Vercel</b> and <b>Render</b>.",
    ]:
        story.append(Paragraph(ab, styles["AbstractBody"]))

    # ==================== PAGES VII-VIII: TABLE OF CONTENTS ====================
    story.append(PageBreak())
    story.append(Paragraph("Table of Contents", styles["FrontHeading"]))
    toc = TableOfContents()
    toc.dotsMinLevel = 0
    toc.levelStyles = [
        ParagraphStyle(fontName="Times-Bold", fontSize=9.8, name="TOCHeading1", leftIndent=0, firstLineIndent=0, spaceBefore=1.6, spaceAfter=0.5, leading=11.4),
        ParagraphStyle(fontName="Times-Roman", fontSize=9.2, name="TOCHeading2", leftIndent=16, firstLineIndent=0, spaceBefore=0.3, spaceAfter=0.3, leading=10.8),
    ]
    story.append(toc)

    # ==================== PAGE IX: FULL-PAGE LIST OF FIGURES ====================
    story.append(PageBreak())
    story.append(Paragraph("List of Figures", styles["FrontHeading"]))
    figure_groups = [
        ("1. Chapter 1: Introduction", [
            "Fig. 1. End-to-End System Flow Block Diagram of InsightAI",
        ]),
        ("2. Chapter 2: Requirement Engineering", [
            "Fig. 2. Use Case Diagram of InsightAI Multi-Tenant BI Platform",
        ]),
        ("3. Chapter 3: Analysis, Conceptual Design &amp; Technical Architecture", [
            "Fig. 3. Four-Tier Technical Architecture of InsightAI",
            "Fig. 4. Frontend React Component, Context Provider &amp; API Client Architecture",
            "Fig. 5. Sequence Diagram: Dataset Upload, Cleaning &amp; Predictive ML Pipeline",
            "Fig. 6. Sequence Diagram: Grounded Ask InsightAI &amp; Executive PDF Generation",
            "Fig. 7. Class &amp; Service Module Diagram of InsightAI Backend",
            "Fig. 8. Context-Level Data Flow Diagram (Level 0 DFD) of InsightAI",
            "Fig. 9. Detailed Data Flow Diagram (Level 1 DFD) of InsightAI",
            "Fig. 10. Entity-Relationship (E-R) Diagram of InsightAI PostgreSQL Schema",
        ]),
        ("4. Chapter 4: Implementation &amp; Testing", [
            "Fig. 11. End-to-End Machine Learning Feature Engineering &amp; Inference Pipeline",
            "Fig. 12. DevOps CI/CD &amp; Production Cloud Deployment Topology",
        ]),
        ("5. Chapter 5: Results &amp; Discussion", [
            "Fig. 13. UI Snapshot: Public Landing Page &amp; Hero Analytics Showcase",
            "Fig. 14. UI Snapshot: Split-Screen Authentication &amp; 1-Click Demo Workspace",
            "Fig. 15. UI Snapshot: Executive Analytics Dashboard ($2.35M Revenue, 52.09% Margin)",
            "Fig. 16. UI Snapshot: RFM Customer Segmentation &amp; K-Means Scatter Plot",
            "Fig. 17. Machine Learning 30-Day Sales Forecast with 90% Confidence Bounds",
            "Fig. 18. Revenue Anomaly Detection Timeline (Isolation Forest &amp; Z-Score Alerts)",
            "Fig. 19. Customer RFM Segment Revenue Contribution &amp; Cohort Distribution (N = 65)",
        ]),
    ]
    _add_grouped_index(story, figure_groups, styles)

    # ==================== PAGE X: FULL-PAGE LIST OF TABLES ====================
    story.append(PageBreak())
    story.append(Paragraph("List of Tables", styles["FrontHeading"]))
    table_groups = [
        ("1. Front Matter", [
            "Abbreviations Table – Standard Technical Acronyms Used Across Chapters",
        ]),
        ("2. Chapter 1: Introduction Tables", [
            "TABLE I. Comparison Between Traditional BI / Spreadsheet Workflows and InsightAI",
        ]),
        ("3. Chapter 2: Requirement Engineering Tables", [
            "TABLE II. Hardware Requirements (Development &amp; End-User Environments)",
            "TABLE III. Software &amp; Runtime Environment Stack Requirements",
            "TABLE IV. Functional Requirements Matrix (FR1 – FR15)",
            "TABLE V. Non-Functional Requirements Specification (NFR1 – NFR6)",
            "TABLE VI. Comprehensive Use-Case Descriptions (UC-01 – UC-07)",
        ]),
        ("4. Chapter 3: Conceptual Design &amp; Architecture Tables", [
            "TABLE VII. Normalized PostgreSQL Database Schema Specification (5 Tables)",
            "TABLE VIII. Core RESTful API Endpoint Contract Specification (22 Routes)",
        ]),
        ("5. Chapter 4: Implementation &amp; Testing Tables", [
            "TABLE IX. Technology Stack Selection Rationale &amp; Justification",
            "TABLE X. Unit Test Cases for Core Backend &amp; Frontend Logic (UTC-001 – UTC-008)",
            "TABLE XI. Integration Test Cases for End-to-End Workflows (ITC-001 – ITC-008)",
        ]),
        ("6. Chapter 5: Results &amp; Discussion Tables", [
            "TABLE XII. Production Environment &amp; Cloud Configuration Variables",
            "TABLE XIII. Quantitative RFM Customer Segmentation Output (Demo Dataset, N = 65)",
            "TABLE XIV. Multi-Model Forecasting Accuracy Comparison (180-Day Demo Series)",
            "TABLE XV. Observed Execution Latency Benchmark Across Pipeline Stages",
        ]),
        ("7. Appendix Tables (Appendices A – D)", [
            "TABLE XVI. Project Team &amp; Guide Allocation Summary (Appendix A)",
            "TABLE XVII. Weekly Project Log Book / Guide Interaction Report (Appendix B)",
            "TABLE XVIII. End-User Operation &amp; Docker Deployment Manual (Appendix C)",
            "TABLE XIX. Verified GitHub Commit &amp; Version History (Appendix D)",
        ]),
    ]
    _add_grouped_index(story, table_groups, styles)

    # ==================== PAGE XI: FULL-PAGE ABBREVIATIONS ====================
    story.append(PageBreak())
    story.append(Paragraph("Abbreviations", styles["FrontHeading"]))
    story.append(make_table(ABBREVIATIONS, [1.85 * inch, 4.55 * inch], styles))

    append_ch1(story, styles, make_table, NextPageTemplate)
    append_ch2_3(story, styles, make_table)
    append_part2(story, styles, make_table)
    doc.multiBuild(story)
    print("Generated", OUT_PDF)


if __name__ == "__main__":
    build_report()
