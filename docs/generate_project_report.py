from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    BaseDocTemplate, Frame, NextPageTemplate, PageBreak, PageTemplate, Paragraph, Spacer, Table, TableStyle,
)
from reportlab.platypus.tableofcontents import TableOfContents

from report_data import ABBREVIATIONS
from report_ch1 import append_ch1
from report_ch2_3 import append_ch2_3
from report_sections_p2 import append_part2

ROOT = Path(__file__).resolve().parent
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
        "FrontHeading": ParagraphStyle("FrontHeading", parent=base["Heading1"], fontName="Times-Bold", fontSize=17, leading=24, alignment=TA_CENTER, spaceBefore=8, spaceAfter=18),
        "ChapterTitle": ParagraphStyle("ChapterTitle", parent=base["Heading1"], fontName="Times-Bold", fontSize=16.5, leading=23, alignment=TA_LEFT, spaceBefore=6, spaceAfter=14, textColor=colors.HexColor("#1E1B4B")),
        "SectionHeading": ParagraphStyle("SectionHeading", parent=base["Heading2"], fontName="Times-Bold", fontSize=13.5, leading=19, spaceBefore=14, spaceAfter=8, textColor=colors.HexColor("#1E293B")),
        "SubHeading": ParagraphStyle("SubHeading", parent=base["Heading3"], fontName="Times-Bold", fontSize=12, leading=17, spaceBefore=10, spaceAfter=5),
        "Body": ParagraphStyle("Body", parent=base["Normal"], fontName="Times-Roman", fontSize=12, leading=19, alignment=TA_JUSTIFY, spaceAfter=10),
        "Bullet": ParagraphStyle("Bullet", parent=base["Normal"], fontName="Times-Roman", fontSize=11.8, leading=18.5, leftIndent=20, firstLineIndent=-10, spaceAfter=7, alignment=TA_JUSTIFY),
        "Caption": ParagraphStyle("Caption", parent=base["Normal"], fontName="Times-Bold", fontSize=10.5, leading=15, alignment=TA_CENTER, spaceBefore=5, spaceAfter=14),
        "TableLabel": ParagraphStyle("TableLabel", parent=base["Normal"], fontName="Times-Bold", fontSize=11, leading=15, alignment=TA_LEFT, spaceBefore=10, spaceAfter=6),
        "RightBlock": ParagraphStyle("RightBlock", parent=base["Normal"], fontName="Times-Roman", fontSize=12, leading=18, alignment=TA_RIGHT),
        "LeftBlock": ParagraphStyle("LeftBlock", parent=base["Normal"], fontName="Times-Roman", fontSize=12, leading=18, alignment=TA_LEFT),
        "Cell": ParagraphStyle("Cell", parent=base["Normal"], fontName="Times-Roman", fontSize=9.8, leading=13.5, alignment=TA_LEFT),
        "CellBold": ParagraphStyle("CellBold", parent=base["Normal"], fontName="Times-Bold", fontSize=10, leading=13.5, alignment=TA_LEFT, textColor=colors.white),
    }


def make_table(rows, col_widths, styles):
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
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    return tbl


def build_report():
    styles = build_styles()
    doc = InsightReportDoc(
        str(OUT_PDF),
        pagesize=A4,
        leftMargin=0.9 * inch,
        rightMargin=0.9 * inch,
        topMargin=0.9 * inch,
        bottomMargin=0.85 * inch,
    )
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="main")
    doc.addPageTemplates([
        PageTemplate(id="Cover", frames=[frame], onPage=_draw_cover),
        PageTemplate(id="Front", frames=[frame], onPage=_draw_front_page),
        PageTemplate(id="Body", frames=[frame], onPage=_draw_body_page),
    ])

    story = []
    story.append(Spacer(1, 0.35 * inch))
    story.append(Paragraph("InsightAI – AI-Powered Business Intelligence Platform", styles["CoverTitle"]))
    story.append(Spacer(1, 0.25 * inch))
    story.append(Paragraph("ACROPOLIS INSTITUTE OF TECHNOLOGY &amp; RESEARCH, INDORE", styles["CoverBold"]))
    story.append(Paragraph("Enlightening Wisdom", styles["CoverSub"]))
    story.append(Spacer(1, 0.2 * inch))
    story.append(Paragraph("A<br/>Project Report", styles["CoverSub"]))
    story.append(Paragraph("Submitted in partial fulfillment of the requirement for the award of degree of", styles["CoverSub"]))
    story.append(Paragraph("<b>Bachelor of Technology</b><br/>In<br/><b>Information Technology</b>", styles["CoverSub"]))
    story.append(Spacer(1, 0.2 * inch))
    story.append(Paragraph("Submitted to<br/><b>RAJIV GANDHI PROUDYOGIKI VISHWAVIDYALAYA,<br/>BHOPAL (M.P.)</b>", styles["CoverSub"]))
    story.append(Spacer(1, 0.45 * inch))

    meta_tbl = Table(
        [[
            Paragraph("<b>Guided By</b><br/>Prof./Dr. [Supervisor Name]<br/>Department of Information Technology", styles["LeftBlock"]),
            Paragraph(
                "<b>Submitted By</b><br/>"
                "Hiral Shah (0827IT231056)<br/>"
                "Arham Mehta (0827IT231031)<br/>"
                "Divyanshu Patil (0827IT231044)<br/>"
                "Hariom Patidar (0827IT231049)",
                styles["RightBlock"],
            ),
        ]],
        colWidths=[3.1 * inch, 3.3 * inch],
    )
    meta_tbl.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP")]))
    story.append(meta_tbl)
    story.append(Spacer(1, 0.7 * inch))
    story.append(Paragraph(
        "<b>DEPARTMENT OF INFORMATION TECHNOLOGY</b><br/>"
        "<b>ACROPOLIS INSTITUTE OF TECHNOLOGY &amp; RESEARCH,</b><br/>"
        "<b>INDORE (M.P.) 453771</b><br/>"
        "<b>2026-2027</b>",
        styles["CoverSub"],
    ))

    story.append(NextPageTemplate("Front"))
    story.append(PageBreak())
    story.append(Paragraph("Declaration", styles["FrontHeading"]))
    story.append(Paragraph(
        "We hereby declare that the work, which is being presented in the project entitled "
        "<b>InsightAI – AI-Powered Business Intelligence Platform</b> in partial fulfillment of the "
        "requirement for the award of the degree of <b>Bachelor of Technology</b>, submitted in the "
        "Department of Information Technology at <b>Acropolis Institute of Technology &amp; Research, Indore</b>, "
        "is an authentic record of our own work carried out under the supervision of "
        "<b>Prof./Dr. [Supervisor Name]</b>. We have not submitted the matter embodied in this report for "
        "the award of any other degree.",
        styles["Body"],
    ))
    story.append(Spacer(1, 0.45 * inch))
    story.append(Paragraph("Hiral Shah (0827IT231056)<br/>Arham Mehta (0827IT231031)<br/>Divyanshu Patil (0827IT231044)<br/>Hariom Patidar (0827IT231049)", styles["RightBlock"]))
    story.append(Spacer(1, 0.8 * inch))
    story.append(Paragraph("Prof./Dr. [Supervisor Name]<br/><b>Supervisor</b>", styles["RightBlock"]))

    story.append(PageBreak())
    story.append(Paragraph("Project Approval Form", styles["FrontHeading"]))
    story.append(Paragraph(
        "I hereby recommend that the project <b>InsightAI – AI-Powered Business Intelligence Platform</b> "
        "prepared under my supervision by <b>Hiral Shah (0827IT231056), Arham Mehta (0827IT231031), "
        "Divyanshu Patil (0827IT231044), and Hariom Patidar (0827IT231049)</b> be accepted in partial "
        "fulfillment of the requirement for the degree of Bachelor of Technology in Information Technology.",
        styles["Body"],
    ))
    story.append(Spacer(1, 0.6 * inch))
    story.append(Paragraph("Prof./Dr. [Supervisor Name]<br/><b>Supervisor</b>", styles["RightBlock"]))
    story.append(Spacer(1, 0.5 * inch))
    story.append(Paragraph("Recommendation concurred in 2026-2027", styles["Body"]))
    story.append(Spacer(1, 0.5 * inch))
    story.append(Paragraph("Prof. [Project Incharge Name]<br/><b>Project Incharge</b>", styles["LeftBlock"]))
    story.append(Spacer(1, 0.5 * inch))
    story.append(Paragraph("Prof. Deepak Singh Chouhan<br/><b>Project Coordinator</b>", styles["LeftBlock"]))

    story.append(PageBreak())
    story.append(Paragraph("Acropolis Institute of Technology &amp; Research", styles["CoverBold"]))
    story.append(Paragraph("Department of Information Technology", styles["CoverBold"]))
    story.append(Spacer(1, 0.15 * inch))
    story.append(Paragraph("Certificate", styles["FrontHeading"]))
    story.append(Paragraph(
        "The project work entitled <b>InsightAI – AI-Powered Business Intelligence Platform</b> submitted by "
        "<b>Hiral Shah (0827IT231056), Arham Mehta (0827IT231031), Divyanshu Patil (0827IT231044), and "
        "Hariom Patidar (0827IT231049)</b> is approved as partial fulfillment for the award of the degree of "
        "Bachelor of Technology in Information Technology by Rajiv Gandhi Proudyogiki Vishwavidyalaya, Bhopal (M.P.).",
        styles["Body"],
    ))
    story.append(Spacer(1, 0.9 * inch))
    story.append(Table(
        [[
            Paragraph("<b>Internal Examiner</b><br/><br/>Name: ............................<br/>Date: ..../..../........", styles["LeftBlock"]),
            Paragraph("<b>External Examiner</b><br/><br/>Name: ............................<br/>Date: ..../..../........", styles["LeftBlock"]),
        ]],
        colWidths=[3.1 * inch, 3.1 * inch],
    ))

    story.append(PageBreak())
    story.append(Paragraph("Acknowledgement", styles["FrontHeading"]))
    for ack in [
        "With deep gratitude and appreciation, we extend our heartfelt thanks to everyone who guided and supported us in bringing <b>InsightAI</b> from an architectural concept to a live cloud-deployed platform.",
        "Foremost, we express our sincere gratitude to our supervisor, <b>Prof./Dr. [Supervisor Name]</b>, whose consistent guidance, technical reviews, and constructive advice helped shape this work.",
        "We also thank our project in-charge <b>Prof. [Project Incharge Name]</b> and project coordinator <b>Prof. Deepak Singh Chouhan</b> for their continuous feedback. We express sincere thanks to <b>Prof. (Dr.) Prashant Lakkadwala</b>, Head, Department of Information Technology, and <b>Dr. S.C. Sharma</b>, Director, AITR, Indore.",
        "Finally, we thank the faculty members, staff of the Department of Information Technology, and our parents for their constant encouragement.",
    ]:
        story.append(Paragraph(ack, styles["Body"]))
    story.append(Spacer(1, 0.3 * inch))
    story.append(Paragraph("Hiral Shah (0827IT231056)<br/>Arham Mehta (0827IT231031)<br/>Divyanshu Patil (0827IT231044)<br/>Hariom Patidar (0827IT231049)", styles["RightBlock"]))

    story.append(PageBreak())
    story.append(Paragraph("Abstract", styles["FrontHeading"]))
    for ab in [
        "Small and mid-sized businesses generate vast volumes of transactional sales, customer, and product data in CSV and Excel spreadsheets, yet lack accessible tools to transform raw records into predictive intelligence without dedicated data engineering teams.",
        "This project, <b>InsightAI – AI-Powered Business Intelligence Platform</b>, addresses these gaps through an end-to-end full-stack web application built with <b>React, TypeScript, Tailwind CSS, Recharts</b> on the frontend and <b>Python, FastAPI, SQLAlchemy, PostgreSQL, Pandas, Scikit-learn, XGBoost, Celery, Redis, and ReportLab</b> on the backend.",
        "InsightAI automatically validates and cleans spreadsheets, computes live KPIs, forecasts 7, 30, or 90 days of sales (Moving Average, Linear Regression, Random Forest, XGBoost), segments customers into five RFM tiers via K-Means, flags revenue anomalies with Isolation Forest, powers a grounded conversational assistant (<b>Ask InsightAI</b>), and exports executive PDF reports. Containerized with Docker and deployed live on Vercel and Render.",
    ]:
        story.append(Paragraph(ab, styles["Body"]))

    story.append(PageBreak())
    story.append(Paragraph("Table of Contents", styles["FrontHeading"]))
    toc = TableOfContents()
    toc.levelStyles = [
        ParagraphStyle(fontName="Times-Bold", fontSize=11, name="TOCHeading1", leftIndent=0, firstLineIndent=0, spaceBefore=5, leading=15),
        ParagraphStyle(fontName="Times-Roman", fontSize=10.5, name="TOCHeading2", leftIndent=18, firstLineIndent=0, spaceBefore=2, leading=14),
    ]
    story.append(toc)

    story.append(PageBreak())
    story.append(Paragraph("List of Figures", styles["FrontHeading"]))
    for f in [
        "Fig. 1. Block Diagram of InsightAI End-to-End Pipeline (Chapter 1)",
        "Fig. 2. Use Case Diagram of InsightAI (Chapter 2)",
        "Fig. 3. Multi-Tier Technical Architecture of InsightAI (Chapter 3)",
        "Fig. 4. Sequence Diagram: Dataset Upload, Cleaning, ML Analysis &amp; Dashboard (Chapter 3)",
        "Fig. 5. Class &amp; Service Module Diagram of InsightAI (Chapter 3)",
        "Fig. 6. Data Flow Diagram (Level 1) of InsightAI (Chapter 3)",
        "Fig. 7. Entity-Relationship (E-R) Diagram of InsightAI PostgreSQL Schema (Chapter 3)",
        "Fig. 8. UI Snapshot: InsightAI Landing Page Hero (Chapter 5)",
        "Fig. 9. UI Snapshot: Executive Analytics Dashboard (Chapter 5)",
        "Fig. 10. UI Snapshot: RFM Customer Segmentation View (Chapter 5)",
        "Fig. 11. UI Snapshot: Split-Screen Authentication &amp; Demo Workspace (Chapter 5)",
        "Fig. 12. 30-Day XGBoost Sales Forecast with 90% Prediction Interval (Chapter 5)",
        "Fig. 13. Isolation Forest Revenue Anomaly Timeline on Demo Dataset (Chapter 5)",
    ]:
        story.append(Paragraph(f, styles["Body"]))

    story.append(PageBreak())
    story.append(Paragraph("List of Tables", styles["FrontHeading"]))
    for t in [
        "TABLE I. Comparison of Existing BI Approaches vs. InsightAI",
        "TABLE II. Hardware Requirements (Developer &amp; End User)",
        "TABLE III. Software Requirements &amp; Technology Stack",
        "TABLE IV. Functional Requirements (FR1 – FR15)",
        "TABLE V. Non-Functional Requirements (NFR1 – NFR6)",
        "TABLE VI. Use-Case Descriptions",
        "TABLE VII. Technology Stack &amp; Justification",
        "TABLE VIII. Unit Test Cases (UTC-001 – UTC-008)",
        "TABLE IX. Integration Test Cases (ITC-001 – ITC-008)",
        "TABLE X. Environment &amp; System Configuration Variables",
        "TABLE XI. Project Log Book (Guide Interaction Report)",
        "TABLE XII. User Manual Operations",
        "TABLE XIII. GitHub Commit &amp; Version History",
    ]:
        story.append(Paragraph(t, styles["Body"]))

    story.append(PageBreak())
    story.append(Paragraph("Abbreviations", styles["FrontHeading"]))
    story.append(make_table(ABBREVIATIONS, [1.8 * inch, 4.6 * inch], styles))

    append_ch1(story, styles, make_table, NextPageTemplate)
    append_ch2_3(story, styles, make_table)
    append_part2(story, styles, make_table)
    doc.multiBuild(story)
    print("Generated", OUT_PDF)


if __name__ == "__main__":
    build_report()
