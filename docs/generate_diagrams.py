from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse, FancyBboxPatch, Polygon, Rectangle

from generate_diagrams_uml import (
    OUT, _arrow, _cylinder, _rbox,
    make_fig1_block, make_fig2_usecase, make_fig3_architecture,
    make_fig3b_frontend_arch, make_fig4_sequence, make_fig4b_sequence_chat_pdf,
)


def _uml_class_box(ax, x, y, w, h, stereo, name, attrs, methods, hdr_fc="#EEF2FF", ec="#3730A3"):
    # 3 distinct compartments stacked vertically inside (x, y, w, h)
    hdr_h = h * 0.24
    attr_h = h * 0.34
    meth_h = h * 0.42
    y_meth = y
    y_attr = y + meth_h
    y_hdr = y + meth_h + attr_h

    ax.add_patch(Rectangle((x, y_hdr), w, hdr_h, fc=hdr_fc, ec=ec, lw=1.8))
    ax.add_patch(Rectangle((x, y_attr), w, attr_h, fc="white", ec=ec, lw=1.6))
    ax.add_patch(Rectangle((x, y_meth), w, meth_h, fc="white", ec=ec, lw=1.6))

    ax.text(x + w / 2, y_hdr + hdr_h * 0.68, stereo, ha="center", va="center", fontsize=11.5, style="italic", color="#475569")
    ax.text(x + w / 2, y_hdr + hdr_h * 0.28, name, ha="center", va="center", fontsize=11.5, fontweight="bold", color="#0F172A")
    ax.text(x + 0.010, y_attr + attr_h - 0.015, "\n".join(attrs), ha="left", va="top", fontsize=9.4, color="#1E293B")
    ax.text(x + 0.010, y_meth + meth_h - 0.015, "\n".join(methods), ha="left", va="top", fontsize=9.4, color="#0F172A")


def make_fig5_class():
    # AUTHENTIC 3-COMPARTMENT UML CLASS DIAGRAM WITH COMPOSITION/DEPENDENCY/MULTIPLICITY
    fig, ax = plt.subplots(figsize=(10.4, 6.6), dpi=240)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    _uml_class_box(
        ax, 0.03, 0.56, 0.28, 0.36, "<<entity / model>>", "Dataset",
        ["- id: int", "- user_id: int", "- status: str", "- quality_report: dict"],
        ["+ get_role_map(): dict", "+ preview_rows(n): list", "+ update_mapping(m): void"],
        hdr_fc="#F5F3FF", ec="#6D28D9",
    )
    _uml_class_box(
        ax, 0.36, 0.56, 0.29, 0.36, "<<service>>", "DataProcessor",
        ["+ ALLOWED_EXT: set", "+ ROLE_KEYWORDS: dict", "- quality_score: float"],
        ["+ validate_filename(f): str", "+ read_dataframe_from_bytes()", "+ process_and_clean_dataset()"],
        hdr_fc="#EEF2FF", ec="#4338CA",
    )
    _uml_class_box(
        ax, 0.70, 0.56, 0.27, 0.36, "<<service>>", "StorageService",
        ["- backend: str", "- base_dir: Path", "- s3_bucket: str"],
        ["+ save_bytes(key, data)", "+ read_bytes(key): bytes", "+ delete_file(key): void"],
        hdr_fc="#EFF6FF", ec="#1D4ED8",
    )

    _uml_class_box(
        ax, 0.03, 0.08, 0.28, 0.36, "<<engine>>", "AnalyticsEngine",
        ["- df: DataFrame", "- role_map: dict", "- filtered_df: DataFrame"],
        ["+ apply_filters(start, end)", "+ compute_overview(): dict", "+ revenue_over_time(): list"],
        hdr_fc="#ECFEFF", ec="#0284C7",
    )
    _uml_class_box(
        ax, 0.36, 0.08, 0.29, 0.36, "<<ml-pipeline>>", "MLPredictorSuite",
        ["- models: list[str]", "- n_clusters: int = 5", "- contamination: float"],
        ["+ forecast_sales(df, h, m)", "+ segment_customers(df)", "+ detect_anomalies(df, c)"],
        hdr_fc="#ECFDF5", ec="#059669",
    )
    _uml_class_box(
        ax, 0.70, 0.08, 0.27, 0.36, "<<service>>", "LLMAndReportService",
        ["- context: dict", "- chart_dpi: int = 180", "- pdf_dir: Path"],
        ["+ compute_grounded_context()", "+ answer_analytics_question()", "+ generate_pdf_report()"],
        hdr_fc="#FFF7ED", ec="#C2410C",
    )

    # UML Dependency dashed arrows & Association lines with Multiplicity labels
    _arrow(ax, 0.31, 0.87, 0.36, 0.87, "<<uses>>", ls="--", fs=8.8, ly_off=0.032)
    _arrow(ax, 0.65, 0.74, 0.70, 0.74, "1    1", ls="-", fs=9.4, ly_off=0.024)
    ax.plot([0.17, 0.17], [0.56, 0.44], color="#1E293B", lw=1.7)
    ax.add_patch(Polygon([[0.17, 0.56], [0.158, 0.538], [0.17, 0.516], [0.182, 0.538]], fc="#1E293B", ec="#1E293B"))
    ax.text(0.19, 0.50, "1 -> 0..*", fontsize=9.2, fontweight="bold", color="#0F172A")

    _arrow(ax, 0.50, 0.56, 0.50, 0.44, "clean df", ls="--", fs=9.6, lx_off=0.052, ly_off=-0.005)
    _arrow(ax, 0.31, 0.26, 0.36, 0.26, "1   1..*", ls="-", fs=9.4, ly_off=0.024)
    _arrow(ax, 0.65, 0.39, 0.70, 0.39, "<<reads>>", ls="--", fs=8.8, ly_off=0.032)

    ax.set_title("UML Class & Service Module Diagram of InsightAI Backend", fontsize=13.5, fontweight="bold", color="#0F172A", pad=8)
    plt.tight_layout()
    fig.savefig(OUT / "fig5_class.png")
    plt.close(fig)


def _dfd_store(ax, x, y, w, h, sid, name):
    # Open-ended parallel bars (classic Yourdon-DeMarco DFD Data Store!)
    ax.add_patch(Rectangle((x, y), w, h, fc="#F8FAFC", ec="none"))
    ax.plot([x, x + w], [y + h, y + h], color="#1E293B", lw=2.0)
    ax.plot([x, x + w], [y, y], color="#1E293B", lw=2.0)
    ax.plot([x, x], [y, y + h], color="#1E293B", lw=2.0)
    div_x = x + w * 0.22
    ax.plot([div_x, div_x], [y, y + h], color="#1E293B", lw=1.5)
    ax.text(x + w * 0.11, y + h / 2, sid, ha="center", va="center", fontsize=11.8, fontweight="bold", color="#4338CA")
    ax.text(div_x + w * 0.39, y + h / 2, name, ha="center", va="center", fontsize=11.5, fontweight="bold", color="#0F172A")


def _dfd_entity(ax, x, y, w, h, name):
    # External Entity sharp rectangle with bold drop border
    ax.add_patch(Rectangle((x + 0.005, y - 0.008), w, h, fc="#CBD5E1", ec="none"))
    ax.add_patch(Rectangle((x, y), w, h, fc="#F5F3FF", ec="#4C1D95", lw=2.0))
    ax.text(x + w / 2, y + h / 2, name, ha="center", va="center", fontsize=11, fontweight="bold", color="#1E1B4B")


def _dfd_process(ax, cx, cy, r, pnum, name, fc="#EEF2FF", ec="#3730A3"):
    # Authentic Yourdon-DeMarco Circle Process!
    c = Circle((cx, cy), r, fc=fc, ec=ec, lw=2.2)
    ax.add_patch(c)
    ax.plot([cx - r * 0.88, cx + r * 0.88], [cy + r * 0.35, cy + r * 0.35], color=ec, lw=1.2)
    ax.text(cx, cy + r * 0.58, pnum, ha="center", va="center", fontsize=11, fontweight="bold", color=ec)
    ax.text(cx, cy - r * 0.18, name, ha="center", va="center", fontsize=11.5, fontweight="bold", color="#0F172A")


def make_fig6a_dfd_level0():
    fig, ax = plt.subplots(figsize=(11.2, 5.2), dpi=240)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    _dfd_entity(ax, 0.04, 0.38, 0.19, 0.22, "Business User /\nExecutive Analyst")
    _dfd_process(ax, 0.50, 0.49, 0.17, "0.0", "InsightAI\nBI & Predictive\nML Platform", fc="#EEF2FF", ec="#3730A3")
    _dfd_entity(ax, 0.77, 0.65, 0.19, 0.18, "External / LLM\nAPI (Optional)")
    _dfd_store(ax, 0.76, 0.20, 0.21, 0.14, "D1", "PostgreSQL &\nFile Store")

    _arrow(ax, 0.23, 0.54, 0.34, 0.54, "CSV/XLSX Upload & Queries", fs=8.8)
    _arrow(ax, 0.34, 0.44, 0.23, 0.44, "KPIs, Forecasts, RFM & PDF", fs=8.8, ly_off=-0.045)
    _arrow(ax, 0.66, 0.56, 0.77, 0.73, "Grounded Prompt", fs=9.8)
    _arrow(ax, 0.77, 0.67, 0.66, 0.50, "Narrative Text", fs=9.8, ly_off=-0.035)
    _arrow(ax, 0.65, 0.41, 0.76, 0.28, "SQL CRUD & Files", fs=9.8)

    ax.set_title("Context-Level Data Flow Diagram (Level 0 DFD) of InsightAI", fontsize=13.5, fontweight="bold", color="#0F172A", pad=8)
    plt.tight_layout()
    fig.savefig(OUT / "fig6a_dfd_level0.png")
    plt.close(fig)


def make_fig6_dfd():
    fig, ax = plt.subplots(figsize=(10.4, 6.4), dpi=240)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    _dfd_entity(ax, 0.03, 0.43, 0.15, 0.16, "Business\nUser")
    _dfd_process(ax, 0.33, 0.75, 0.105, "1.0", "Auth &\nUpload", fc="#EEF2FF", ec="#4338CA")
    _dfd_process(ax, 0.33, 0.27, 0.105, "2.0", "Clean &\nMap Roles", fc="#EFF6FF", ec="#1D4ED8")
    _dfd_process(ax, 0.60, 0.75, 0.105, "3.0", "KPIs & ML\nInference", fc="#ECFEFF", ec="#0284C7")
    _dfd_process(ax, 0.60, 0.27, 0.105, "4.0", "Ask AI &\nPDF Report", fc="#ECFDF5", ec="#059669")

    _dfd_store(ax, 0.79, 0.72, 0.18, 0.11, "D1", "Users &\nDatasets DB")
    _dfd_store(ax, 0.79, 0.46, 0.18, 0.11, "D2", "Raw & Clean\nFile Store")
    _dfd_store(ax, 0.79, 0.20, 0.18, 0.11, "D3", "ML Results\n& PDFs")

    _arrow(ax, 0.18, 0.56, 0.24, 0.71, "Creds & File", fs=9.4)
    _arrow(ax, 0.33, 0.645, 0.33, 0.375, "Raw Bytes", fs=9.4, lx_off=-0.05, ly_off=-0.01)
    _arrow(ax, 0.42, 0.33, 0.51, 0.70, "Clean DF", fs=9.4, lx_off=-0.035, ly_off=0.05)
    _arrow(ax, 0.60, 0.645, 0.60, 0.375, "KPIs & ML", fs=9.4, lx_off=0.05, ly_off=-0.065)
    # Route 1.0 -> D1 cleanly ABOVE Circle 3.0!
    ax.plot([0.33, 0.33, 0.88], [0.855, 0.91, 0.91], color="#1E293B", lw=1.6)
    _arrow(ax, 0.88, 0.91, 0.88, 0.83, "JWT & Meta", fs=10.4, lx_off=-0.12, ly_off=0.02)
    # Route 2.0 -> D2 cleanly across middle gap (y=0.52) with label centered in free left span
    ax.plot([0.41, 0.48, 0.79], [0.34, 0.52, 0.52], color="#1E293B", lw=1.6)
    _arrow(ax, 0.74, 0.52, 0.79, 0.52, "", fs=10.4)
    ax.text(0.65, 0.545, "Save Clean CSV", ha="center", va="bottom", fontsize=9.4, fontweight="bold", color="#0F172A",
            bbox=dict(boxstyle="round,pad=0.14", fc="white", ec="#CBD5E1", lw=0.6))
    # Route 3.0 -> D3 cleanly via elbow (right then down) so zero overlap with D2 arrow!
    ax.plot([0.705, 0.745, 0.745], [0.73, 0.73, 0.29], color="#1E293B", lw=1.6)
    _arrow(ax, 0.745, 0.29, 0.79, 0.29, "", fs=10.4)
    ax.text(0.745, 0.635, "Store\nJSON", ha="center", va="center", fontsize=11.5, fontweight="bold", color="#0F172A",
            bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="#CBD5E1", lw=0.6))
    _arrow(ax, 0.705, 0.25, 0.79, 0.25, "PDF Binary", fs=10.4, ly_off=-0.038)
    # Route 4.0 -> Business User cleanly BELOW Circle 2.0!
    ax.plot([0.60, 0.60, 0.105], [0.165, 0.08, 0.08], color="#1E293B", lw=1.6)
    _arrow(ax, 0.105, 0.08, 0.105, 0.43, "Dashboards, Chat & PDF", fs=9.8, lx_off=0.22, ly_off=-0.18)

    ax.set_title("Detailed Data Flow Diagram (Level 1 DFD) of InsightAI", fontsize=13.5, fontweight="bold", color="#0F172A", pad=8)
    plt.tight_layout()
    fig.savefig(OUT / "fig6_dfd.png")
    plt.close(fig)


def _crows_foot_h(ax, x_one, x_many, y, label="", fc_col="#1E293B"):
    # Horizontal line with || (one) on left/right and |< (many fork) on target side
    ax.plot([x_one, x_many], [y, y], color=fc_col, lw=1.7)
    s = 1 if x_many > x_one else -1
    # One bar (||)
    ax.plot([x_one + s * 0.012, x_one + s * 0.012], [y - 0.014, y + 0.014], color=fc_col, lw=1.7)
    # Crow's foot fork (|<)
    ax.plot([x_many - s * 0.018, x_many], [y, y + 0.016], color=fc_col, lw=1.7)
    ax.plot([x_many - s * 0.018, x_many], [y, y - 0.016], color=fc_col, lw=1.7)
    ax.plot([x_many - s * 0.022, x_many - s * 0.022], [y - 0.014, y + 0.014], color=fc_col, lw=1.7)
    if label:
        ax.text((x_one + x_many) / 2, y + 0.018, label, ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#3730A3")


def _crows_foot_v(ax, x_one, y_one, x_many, y_many, label="", fc_col="#1E293B"):
    ax.plot([x_one, x_many], [y_one, y_many], color=fc_col, lw=1.7)
    # One perpendicular bar near top
    ax.plot([x_one - 0.014, x_one + 0.014], [y_one - 0.012, y_one - 0.012], color=fc_col, lw=1.7)
    # Crow's foot fork near bottom
    ax.plot([x_many, x_many - 0.014], [y_many, y_many + 0.018], color=fc_col, lw=1.7)
    ax.plot([x_many, x_many + 0.014], [y_many, y_many + 0.018], color=fc_col, lw=1.7)
    ax.plot([x_many - 0.014, x_many + 0.014], [y_many + 0.022, y_many + 0.022], color=fc_col, lw=1.7)
    if label:
        ax.text((x_one + x_many) / 2 + 0.015, (y_one + y_many) / 2, label, ha="left", va="center", fontsize=8.3, fontweight="bold", color="#3730A3")


def make_fig7_er():
    # AUTHENTIC CROW'S FOOT RELATIONAL E-R DIAGRAM
    fig, ax = plt.subplots(figsize=(10.4, 6.4), dpi=240)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    entities = [
        (0.03, 0.56, 0.24, 0.35, "USERS", "#F5F3FF", "#6D28D9",
         ["PK  id (INTEGER)", "    name, email (UNIQUE)", "    hashed_password", "    role, company", "    created_at (TZ)"]),
        (0.37, 0.56, 0.27, 0.35, "DATASETS", "#EEF2FF", "#4338CA",
         ["PK  id (INTEGER)", "FK  user_id -> users.id", "    name, file_path", "    cleaned_file_path", "    row_count, status, quality"]),
        (0.73, 0.56, 0.24, 0.35, "DATASET_COLUMNS", "#EFF6FF", "#1D4ED8",
         ["PK  id (INTEGER)", "FK  dataset_id -> datasets.id", "    column_name", "    detected_type, role", "    missing_cnt, unique_cnt"]),
        (0.16, 0.07, 0.28, 0.31, "REPORTS", "#ECFDF5", "#059669",
         ["PK  id (INTEGER)", "FK  user_id -> users.id", "FK  dataset_id -> datasets.id", "    title, report_path", "    status, created_at"]),
        (0.56, 0.07, 0.29, 0.31, "ANALYTICS_RESULTS", "#ECFEFF", "#0284C7",
         ["PK  id (INTEGER)", "FK  dataset_id -> datasets.id", "    analysis_type", "    results_json (JSON)", "    created_at (TZ)"]),
    ]
    for x, y, w, h, title, fc, ec, fields in entities:
        hdr_h = 0.075
        ax.add_patch(Rectangle((x, y + h - hdr_h), w, hdr_h, fc=ec, ec=ec, lw=1.8))
        ax.add_patch(Rectangle((x, y), w, h - hdr_h, fc=fc, ec=ec, lw=1.8))
        ax.text(x + w / 2, y + h - hdr_h / 2, title, ha="center", va="center", fontsize=11.5, fontweight="bold", color="white")
        ax.text(x + 0.012, y + h - hdr_h - 0.015, "\n".join(fields), ha="left", va="top", fontsize=11.8, color="#0F172A", family="monospace")

    # Pure Orthogonal Crow's Foot 1-to-Many (|| --- |<) connectors!
    _crows_foot_h(ax, 0.27, 0.37, 0.74, "1 : N owns")
    _crows_foot_h(ax, 0.64, 0.73, 0.74, "1 : N has")
    ax.plot([0.15, 0.15, 0.24], [0.56, 0.46, 0.46], color="#1E293B", lw=1.7)
    _crows_foot_v(ax, 0.24, 0.46, 0.24, 0.38, "1 : N exports")
    ax.plot([0.45, 0.45, 0.36], [0.56, 0.46, 0.46], color="#1E293B", lw=1.7)
    _crows_foot_v(ax, 0.36, 0.46, 0.36, 0.38, "1 : N summarizes")
    ax.plot([0.56, 0.56, 0.70], [0.56, 0.46, 0.46], color="#1E293B", lw=1.7)
    _crows_foot_v(ax, 0.70, 0.46, 0.70, 0.38, "1 : N caches")

    ax.set_title("Crow's Foot Entity-Relationship (E-R) Diagram of InsightAI Schema", fontsize=13.5, fontweight="bold", color="#0F172A", pad=8)
    plt.tight_layout()
    fig.savefig(OUT / "fig7_er.png")
    plt.close(fig)


def make_fig_ml_pipeline():
    fig, ax = plt.subplots(figsize=(10.2, 6.2), dpi=240)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    _cylinder(ax, 0.02, 0.34, 0.16, 0.32, "Cleaned\nTransactional\nDataFrame\n(CSV / Mem)", fc="#F5F3FF", ec="#6D28D9", fs=10.6)

    tracks = [
        (0.68, "#EEF2FF", "#4338CA",
         "Track A: Time-Series Prep\nDaily Resample, Lag-1/7/14,\n7d Rolling Mean & Fourier Sin/Cos",
         "XGBoost / Random Forest /\nLinear Reg / Moving Avg\n+ 90% Residual Intervals"),
        (0.38, "#EFF6FF", "#1D4ED8",
         "Track B: RFM Aggregation\nCustomer Recency, Frequency,\nMonetary + StandardScaler",
         "K-Means Clustering (k=5)\nVIP, Loyal, Potential,\nAt-Risk & Lost Cohorts"),
        (0.08, "#ECFEFF", "#0284C7",
         "Track C: Outlier Matrix\nDaily Revenue & Order Count\nDistribution Vectors",
         "Isolation Forest + Z-Score\n+ 1.5x IQR Cross-Check\nSeverity & % Deviation"),
    ]
    for y, fc, ec, left_txt, right_txt in tracks:
        _rbox(ax, 0.23, y, 0.26, 0.22, left_txt, fc=fc, ec=ec, fs=10.2, lw=1.8)
        _rbox(ax, 0.54, y, 0.24, 0.22, right_txt, fc=fc, ec=ec, fs=10.2, lw=1.8)
        _arrow(ax, 0.18, 0.50, 0.23, y + 0.11, lw=1.6)
        _arrow(ax, 0.49, y + 0.11, 0.54, y + 0.11, lw=1.6)
        _arrow(ax, 0.795, y + 0.11, 0.825, 0.50, lw=1.6)

    _rbox(ax, 0.84, 0.34, 0.145, 0.32, "AnalyticsResult\nPostgreSQL JSON\n& Interactive\nRecharts UI", fc="#ECFDF5", ec="#059669", fs=10.6, lw=2.0)

    ax.set_title("Machine Learning Feature Engineering & Multi-Track Inference Pipeline", fontsize=13.5, fontweight="bold", color="#0F172A", pad=8)
    plt.tight_layout()
    fig.savefig(OUT / "fig_ml_pipeline.png")
    plt.close(fig)


def make_fig_ci_deploy():
    fig, ax = plt.subplots(figsize=(10.2, 5.9), dpi=240)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    _rbox(ax, 0.03, 0.56, 0.23, 0.28, "GitHub Repository\nhiral1609/InsightAI\nBranch: main", fc="#F5F3FF", ec="#6D28D9", fs=9.8, lw=1.8)
    _rbox(ax, 0.03, 0.14, 0.23, 0.28, "GitHub Actions CI\n- Backend Pytest (7/7)\n- Frontend Vitest (4/4)\n- Ruff & Strict TSC", fc="#EEF2FF", ec="#4338CA", fs=10.4, lw=1.8)

    _rbox(ax, 0.36, 0.56, 0.28, 0.28, "Vercel Global Edge CDN\ninsight-ai-opal-five.vercel.app\nVite React 18 SPA + vercel.json", fc="#EFF6FF", ec="#1D4ED8", fs=10.6, lw=1.8)
    _rbox(ax, 0.36, 0.14, 0.28, 0.28, "Render Cloud Container\ninsightai-backend-xcbq.onrender.com\nDocker + Uvicorn + FastAPI", fc="#ECFEFF", ec="#0284C7", fs=9.3, lw=1.8)

    _cylinder(ax, 0.73, 0.54, 0.24, 0.30, "PostgreSQL 16 (SSL)\nSQLAlchemy 2.0\nSQLite Fallback (Dev)", fc="#ECFDF5", ec="#059669", fs=10.4)
    _rbox(ax, 0.73, 0.14, 0.24, 0.28, "Storage & Background\nLocal / AWS S3 Artifacts\nRedis 7 + Celery Worker", fc="#FFF7ED", ec="#C2410C", fs=10.4, lw=1.8)

    _arrow(ax, 0.145, 0.56, 0.145, 0.42, "Push Trigger", fs=9.8, lx_off=0.05)
    _arrow(ax, 0.26, 0.70, 0.36, 0.70, "Auto Deploy", fs=9.8)
    _arrow(ax, 0.26, 0.28, 0.36, 0.28, "Docker Build", fs=9.8)
    _arrow(ax, 0.50, 0.56, 0.50, 0.42, "HTTPS / CORS /health", fs=9.8, lx_off=0.07)
    _arrow(ax, 0.64, 0.34, 0.73, 0.66, "SQL ORM", fs=9.8)
    _arrow(ax, 0.64, 0.28, 0.73, 0.28, "Queue / I/O", fs=9.8)

    ax.set_title("DevOps CI/CD & Production Cloud Deployment Topology", fontsize=13.5, fontweight="bold", color="#0F172A", pad=8)
    plt.tight_layout()
    fig.savefig(OUT / "fig_ci_deploy.png")
    plt.close(fig)


def make_fig_rfm_results():
    segments = ["VIP\nCustomers", "Loyal\nCustomers", "Potential\nCustomers", "At-Risk\nCustomers", "Lost\nCustomers"]
    revenues_k = [1027.88, 610.80, 290.35, 211.08, 207.85]
    counts = [10, 18, 8, 18, 11]
    palette = ["#6D28D9", "#2563EB", "#10B981", "#F59E0B", "#EF4444"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.0, 4.8), dpi=240)
    bars1 = ax1.bar(segments, revenues_k, color=palette, width=0.58, edgecolor="#1E293B", linewidth=0.8)
    ax1.set_title("Revenue Contribution by RFM Cohort", fontsize=12, fontweight="bold", color="#0F172A")
    ax1.set_ylabel("Total Revenue ($ Thousands)", fontsize=11)
    ax1.tick_params(axis="x", labelsize=9.2)
    ax1.grid(axis="y", linestyle="--", alpha=0.4)
    for b, val in zip(bars1, revenues_k):
        ax1.text(b.get_x() + b.get_width() / 2, val + 24, f"${val:,.0f}K", ha="center", va="bottom", fontsize=11.5, fontweight="bold")
    ax1.set_ylim(0, 1180)

    bars2 = ax2.bar(segments, counts, color=palette, width=0.58, edgecolor="#1E293B", linewidth=0.8)
    ax2.set_title("Customer Count Distribution (N = 65)", fontsize=12, fontweight="bold", color="#0F172A")
    ax2.set_ylabel("Number of Customers", fontsize=11)
    ax2.tick_params(axis="x", labelsize=9.2)
    ax2.grid(axis="y", linestyle="--", alpha=0.4)
    for b, val in zip(bars2, counts):
        ax2.text(b.get_x() + b.get_width() / 2, val + 0.45, f"{val}", ha="center", va="bottom", fontsize=11.8, fontweight="bold")
    ax2.set_ylim(0, 22)

    plt.tight_layout()
    fig.savefig(OUT / "fig_rfm_results.png")
    plt.close(fig)




def make_fig_gantt():
    # Authentic Project Timeline / Gantt Chart across 16 Weeks & 7 Iterative Phases
    fig, ax = plt.subplots(figsize=(10.4, 5.6), dpi=240)
    tasks = [
        ("Phase 7: QA, Docker & Cloud Deploy", 13, 4, "#C2410C"),
        ("Phase 6: Cold-Start Warmup & UI Polish", 11, 3, "#059669"),
        ("Phase 5: Grounded Chat & ReportLab PDF", 9, 3, "#0284C7"),
        ("Phase 4: XGBoost, RFM & Anomaly ML", 6, 4, "#1D4ED8"),
        ("Phase 3: AnalyticsEngine & Dashboard UI", 4, 3, "#4338CA"),
        ("Phase 2: DataProcessor Cleaner & Storage", 2, 3, "#6D28D9"),
        ("Phase 1: Synopsis, SRS, ER & JWT Auth", 1, 2.5, "#312E81"),
    ]
    for idx, (label, start_w, dur_w, col) in enumerate(tasks):
        ax.barh(idx, dur_w, left=start_w - 0.5, height=0.55, color=col, edgecolor="#0F172A", linewidth=1.0, alpha=0.92)
        ax.text(start_w - 0.5 + dur_w / 2, idx, f"W{int(start_w)}–W{int(start_w + dur_w - 0.5)}",
                ha="center", va="center", color="white", fontsize=9.5, fontweight="bold")
    ax.set_yticks(range(len(tasks)))
    ax.set_yticklabels([t[0] for t in tasks], fontsize=10.5, fontweight="bold", color="#0F172A")
    ax.set_xticks(range(1, 17))
    ax.set_xticklabels([f"W{w}" for w in range(1, 17)], fontsize=9.5, fontweight="bold")
    ax.set_xlim(0.3, 16.8)
    ax.set_xlabel("Academic Project Timeline (Weeks 1 – 16)", fontsize=11, fontweight="bold", color="#1E293B")
    ax.set_title("Project Planning & Iterative Delivery Gantt Chart (InsightAI)", fontsize=13.5, fontweight="bold", color="#0F172A", pad=10)
    ax.grid(axis="x", linestyle="--", alpha=0.45)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    plt.tight_layout()
    fig.savefig(OUT / "fig_gantt.png")
    plt.close(fig)


if __name__ == "__main__":
    make_fig1_block()
    make_fig2_usecase()
    make_fig3_architecture()
    make_fig3b_frontend_arch()
    make_fig4_sequence()
    make_fig4b_sequence_chat_pdf()
    make_fig5_class()
    make_fig6a_dfd_level0()
    make_fig6_dfd()
    make_fig7_er()
    make_fig_ml_pipeline()
    make_fig_ci_deploy()
    make_fig_rfm_results()
    make_fig_gantt()
    print("Regenerated ALL 13 crisp standard-notation diagrams in", OUT)
