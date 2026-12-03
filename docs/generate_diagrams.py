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
    hdr_h = h * 0.24
    attr_h = h * 0.35
    meth_h = h * 0.41
    y_meth = y
    y_attr = y + meth_h
    y_hdr = y + meth_h + attr_h

    ax.add_patch(Rectangle((x, y_hdr), w, hdr_h, fc=hdr_fc, ec=ec, lw=2.0))
    ax.add_patch(Rectangle((x, y_attr), w, attr_h, fc="white", ec=ec, lw=1.8))
    ax.add_patch(Rectangle((x, y_meth), w, meth_h, fc="white", ec=ec, lw=1.8))

    ax.text(x + w / 2, y_hdr + hdr_h * 0.70, stereo, ha="center", va="center", fontsize=11.0, style="italic", color="#475569")
    ax.text(x + w / 2, y_hdr + hdr_h * 0.27, name, ha="center", va="center", fontsize=12.4, fontweight="bold", color="#0F172A")
    ax.text(x + 0.010, y_attr + attr_h - 0.014, "\n".join(attrs), ha="left", va="top", fontsize=10.4, color="#1E293B", linespacing=1.22)
    ax.text(x + 0.010, y_meth + meth_h - 0.014, "\n".join(methods), ha="left", va="top", fontsize=10.2, color="#0F172A", linespacing=1.22)


def make_fig5_class():
    fig, ax = plt.subplots(figsize=(9.4, 6.7), dpi=240)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    _uml_class_box(
        ax, 0.02, 0.56, 0.28, 0.37, "<<entity / model>>", "Dataset",
        ["- id: int", "- user_id: int", "- status: str", "- quality_report: dict"],
        ["+ get_role_map(): dict", "+ preview_rows(n): list", "+ update_mapping(m)"],
        hdr_fc="#F5F3FF", ec="#6D28D9",
    )
    _uml_class_box(
        ax, 0.355, 0.56, 0.29, 0.37, "<<service>>", "DataProcessor",
        ["+ ALLOWED_EXT: set", "+ ROLE_KEYWORDS: dict", "- quality_score: float"],
        ["+ validate_filename(f)", "+ read_bytes_to_df()", "+ clean_and_map()"],
        hdr_fc="#EEF2FF", ec="#4338CA",
    )
    _uml_class_box(
        ax, 0.70, 0.56, 0.28, 0.37, "<<service>>", "StorageService",
        ["- backend: str", "- base_dir: Path", "- s3_bucket: str"],
        ["+ save_bytes(key, b)", "+ read_bytes(key)", "+ delete_file(key)"],
        hdr_fc="#EFF6FF", ec="#1D4ED8",
    )

    _uml_class_box(
        ax, 0.02, 0.06, 0.28, 0.37, "<<engine>>", "AnalyticsEngine",
        ["- df: DataFrame", "- role_map: dict", "- filtered_df: DataFrame"],
        ["+ apply_filters(s, e)", "+ compute_overview()", "+ revenue_series()"],
        hdr_fc="#ECFEFF", ec="#0284C7",
    )
    _uml_class_box(
        ax, 0.355, 0.06, 0.29, 0.37, "<<ml-pipeline>>", "MLPredictorSuite",
        ["- models: list[str]", "- n_clusters: int = 5", "- contamination: float"],
        ["+ forecast_sales(df, h)", "+ segment_rfm(df)", "+ detect_anomalies(df)"],
        hdr_fc="#ECFDF5", ec="#059669",
    )
    _uml_class_box(
        ax, 0.70, 0.06, 0.28, 0.37, "<<service>>", "LLMAndReportSvc",
        ["- context: dict", "- chart_dpi: int = 180", "- pdf_dir: Path"],
        ["+ build_context()", "+ answer_question()", "+ export_pdf_report()"],
        hdr_fc="#FFF7ED", ec="#C2410C",
    )

    _arrow(ax, 0.30, 0.89, 0.355, 0.89, "<<uses>>", ls="--", fs=9.6, ly_off=0.036)
    _arrow(ax, 0.645, 0.74, 0.70, 0.74, "1    1", ls="-", fs=10.2, ly_off=0.025)
    ax.plot([0.16, 0.16], [0.56, 0.43], color="#1E293B", lw=1.9)
    ax.add_patch(Polygon([[0.16, 0.56], [0.148, 0.538], [0.16, 0.516], [0.172, 0.538]], fc="#1E293B", ec="#1E293B"))
    ax.text(0.18, 0.495, "1 -> 0..*", fontsize=10.4, fontweight="bold", color="#0F172A")

    _arrow(ax, 0.50, 0.56, 0.50, 0.43, "clean df", ls="--", fs=10.4, lx_off=0.062, ly_off=-0.005)
    _arrow(ax, 0.30, 0.24, 0.355, 0.24, "1   1..*", ls="-", fs=10.2, ly_off=0.025)
    _arrow(ax, 0.645, 0.38, 0.70, 0.38, "<<reads>>", ls="--", fs=9.6, ly_off=0.036)

    ax.set_title("UML Class & Service Module Diagram of InsightAI Backend", fontsize=14.8, fontweight="bold", color="#0F172A", pad=8)
    plt.tight_layout()
    fig.savefig(OUT / "fig5_class.png")
    plt.close(fig)


def _dfd_store(ax, x, y, w, h, sid, name):
    ax.add_patch(Rectangle((x, y), w, h, fc="#F8FAFC", ec="none"))
    ax.plot([x, x + w], [y + h, y + h], color="#1E293B", lw=2.2)
    ax.plot([x, x + w], [y, y], color="#1E293B", lw=2.2)
    ax.plot([x, x], [y, y + h], color="#1E293B", lw=2.2)
    div_x = x + w * 0.23
    ax.plot([div_x, div_x], [y, y + h], color="#1E293B", lw=1.7)
    ax.text(x + w * 0.115, y + h / 2, sid, ha="center", va="center", fontsize=12.4, fontweight="bold", color="#4338CA")
    ax.text(div_x + w * 0.385, y + h / 2, name, ha="center", va="center", fontsize=11.6, fontweight="bold", color="#0F172A", linespacing=1.18)


def _dfd_entity(ax, x, y, w, h, name):
    ax.add_patch(Rectangle((x + 0.006, y - 0.009), w, h, fc="#CBD5E1", ec="none"))
    ax.add_patch(Rectangle((x, y), w, h, fc="#F5F3FF", ec="#4C1D95", lw=2.2))
    ax.text(x + w / 2, y + h / 2, name, ha="center", va="center", fontsize=12.2, fontweight="bold", color="#1E1B4B", linespacing=1.2)


def _dfd_process(ax, cx, cy, r, pnum, name, fc="#EEF2FF", ec="#3730A3"):
    c = Circle((cx, cy), r, fc=fc, ec=ec, lw=2.4)
    ax.add_patch(c)
    ax.plot([cx - r * 0.88, cx + r * 0.88], [cy + r * 0.35, cy + r * 0.35], color=ec, lw=1.4)
    ax.text(cx, cy + r * 0.58, pnum, ha="center", va="center", fontsize=12.2, fontweight="bold", color=ec)
    ax.text(cx, cy - r * 0.17, name, ha="center", va="center", fontsize=12.0, fontweight="bold", color="#0F172A", linespacing=1.18)


def make_fig6a_dfd_level0():
    fig, ax = plt.subplots(figsize=(9.6, 6.2), dpi=240)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    _dfd_entity(ax, 0.03, 0.37, 0.21, 0.24, "Business User /\nExecutive Analyst")
    _dfd_process(ax, 0.50, 0.49, 0.18, "0.0", "InsightAI\nBI & Predictive\nML Platform", fc="#EEF2FF", ec="#3730A3")
    _dfd_entity(ax, 0.76, 0.66, 0.21, 0.20, "External / LLM\nAPI (Optional)")
    _dfd_store(ax, 0.75, 0.18, 0.22, 0.15, "D1", "PostgreSQL &\nFile Store")

    _arrow(ax, 0.24, 0.54, 0.33, 0.54, "CSV/XLSX & Queries", fs=10.2, ly_off=0.03)
    _arrow(ax, 0.33, 0.44, 0.24, 0.44, "KPIs, ML & PDF", fs=10.2, ly_off=-0.04)
    _arrow(ax, 0.67, 0.56, 0.76, 0.74, "Grounded Prompt", fs=10.5, ly_off=0.025)
    _arrow(ax, 0.76, 0.68, 0.67, 0.50, "Narrative Text", fs=10.5, ly_off=-0.035)
    _arrow(ax, 0.66, 0.41, 0.75, 0.27, "SQL & Files", fs=10.5)

    ax.set_title("Context-Level Data Flow Diagram (Level 0 DFD) of InsightAI", fontsize=14.8, fontweight="bold", color="#0F172A", pad=8)
    plt.tight_layout()
    fig.savefig(OUT / "fig6a_dfd_level0.png")
    plt.close(fig)


def make_fig6_dfd():
    fig, ax = plt.subplots(figsize=(9.2, 6.7), dpi=240)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    _dfd_entity(ax, 0.02, 0.42, 0.16, 0.18, "Business\nUser")
    _dfd_process(ax, 0.32, 0.75, 0.112, "1.0", "Auth &\nUpload", fc="#EEF2FF", ec="#4338CA")
    _dfd_process(ax, 0.32, 0.27, 0.112, "2.0", "Clean &\nMap Roles", fc="#EFF6FF", ec="#1D4ED8")
    _dfd_process(ax, 0.60, 0.75, 0.112, "3.0", "KPIs & ML\nInference", fc="#ECFEFF", ec="#0284C7")
    _dfd_process(ax, 0.60, 0.27, 0.112, "4.0", "Ask AI &\nPDF Report", fc="#ECFDF5", ec="#059669")

    _dfd_store(ax, 0.785, 0.71, 0.195, 0.125, "D1", "Users &\nDatasets DB")
    _dfd_store(ax, 0.785, 0.45, 0.195, 0.125, "D2", "Raw & Clean\nFile Store")
    _dfd_store(ax, 0.785, 0.19, 0.195, 0.125, "D3", "ML Results\n& PDFs")

    _arrow(ax, 0.18, 0.56, 0.23, 0.71, "Creds & File", fs=10.5, lx_off=-0.02, ly_off=0.025)
    _arrow(ax, 0.32, 0.638, 0.32, 0.382, "Raw Bytes", fs=10.5, lx_off=-0.055, ly_off=-0.01)
    _arrow(ax, 0.41, 0.34, 0.51, 0.69, "Clean DF", fs=10.5, lx_off=-0.045, ly_off=0.065)
    _arrow(ax, 0.60, 0.638, 0.60, 0.382, "KPIs & ML", fs=10.5, lx_off=0.055, ly_off=-0.08)

    # 1.0 -> D1 cleanly along top margin
    ax.plot([0.32, 0.32, 0.88], [0.862, 0.925, 0.925], color="#1E293B", lw=1.8)
    _arrow(ax, 0.88, 0.925, 0.88, 0.835, "", fs=10.5)
    ax.text(0.65, 0.925, "JWT & Metadata", ha="center", va="center", fontsize=10.6, fontweight="bold", color="#0F172A",
            bbox=dict(boxstyle="round,pad=0.14", fc="white", ec="#CBD5E1", lw=0.6))

    # 2.0 -> D2 across clean horizontal span (badge placed in empty middle lane x=0.49)
    ax.plot([0.415, 0.47, 0.785], [0.34, 0.512, 0.512], color="#1E293B", lw=1.8)
    _arrow(ax, 0.73, 0.512, 0.785, 0.512, "", fs=10.5)
    ax.text(0.665, 0.535, "Save Clean CSV", ha="center", va="bottom", fontsize=10.4, fontweight="bold", color="#0F172A",
            bbox=dict(boxstyle="round,pad=0.14", fc="white", ec="#CBD5E1", lw=0.6))

    # 3.0 -> D3 cleanly along vertical elbow
    ax.plot([0.712, 0.742, 0.742], [0.73, 0.73, 0.285], color="#1E293B", lw=1.8)
    _arrow(ax, 0.742, 0.285, 0.785, 0.285, "", fs=10.5)
    ax.text(0.742, 0.63, "Store\nJSON", ha="center", va="center", fontsize=10.6, fontweight="bold", color="#0F172A",
            bbox=dict(boxstyle="round,pad=0.14", fc="white", ec="#CBD5E1", lw=0.6))

    # 4.0 -> D3
    _arrow(ax, 0.712, 0.22, 0.785, 0.22, "PDF Bin", fs=10.0, ly_off=-0.032, lx_off=-0.015)

    # 4.0 -> User return along bottom
    ax.plot([0.60, 0.60, 0.10], [0.158, 0.065, 0.065], color="#1E293B", lw=1.8)
    _arrow(ax, 0.10, 0.065, 0.10, 0.42, "Dashboards, Chat & PDF", fs=10.8, lx_off=0.23, ly_off=-0.178)

    ax.set_title("Detailed Data Flow Diagram (Level 1 DFD) of InsightAI", fontsize=14.8, fontweight="bold", color="#0F172A", pad=8)
    plt.tight_layout()
    fig.savefig(OUT / "fig6_dfd.png")
    plt.close(fig)


def _crows_foot_h(ax, x_one, x_many, y, label="", fc_col="#1E293B"):
    ax.plot([x_one, x_many], [y, y], color=fc_col, lw=1.9)
    s = 1 if x_many > x_one else -1
    ax.plot([x_one + s * 0.012, x_one + s * 0.012], [y - 0.015, y + 0.015], color=fc_col, lw=1.9)
    ax.plot([x_many - s * 0.018, x_many], [y, y + 0.017], color=fc_col, lw=1.9)
    ax.plot([x_many - s * 0.018, x_many], [y, y - 0.017], color=fc_col, lw=1.9)
    ax.plot([x_many - s * 0.022, x_many - s * 0.022], [y - 0.015, y + 0.015], color=fc_col, lw=1.9)
    if label:
        ax.text((x_one + x_many) / 2, y + 0.022, label, ha="center", va="bottom", fontsize=10.2, fontweight="bold", color="#3730A3",
                bbox=dict(boxstyle="round,pad=0.10", fc="white", ec="#CBD5E1", lw=0.5))


def _crows_foot_v(ax, x_one, y_one, x_many, y_many, label="", fc_col="#1E293B"):
    ax.plot([x_one, x_many], [y_one, y_many], color=fc_col, lw=1.9)
    ax.plot([x_one - 0.014, x_one + 0.014], [y_one - 0.012, y_one - 0.012], color=fc_col, lw=1.9)
    ax.plot([x_many, x_many - 0.015], [y_many, y_many + 0.019], color=fc_col, lw=1.9)
    ax.plot([x_many, x_many + 0.015], [y_many, y_many + 0.019], color=fc_col, lw=1.9)
    ax.plot([x_many - 0.015, x_many + 0.015], [y_many + 0.023, y_many + 0.023], color=fc_col, lw=1.9)
    if label:
        ax.text((x_one + x_many) / 2 + 0.016, (y_one + y_many) / 2, label, ha="left", va="center", fontsize=10.0, fontweight="bold", color="#3730A3")


def make_fig7_er():
    # TALLER CANVAS + SANS-SERIF CLEAN TYPOGRAPHY SO 100% OF TEXT FITS INSIDE BOXES AT LARGE FONT!
    fig, ax = plt.subplots(figsize=(9.4, 6.7), dpi=240)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    entities = [
        (0.02, 0.56, 0.26, 0.36, "USERS", "#F5F3FF", "#6D28D9",
         ["PK  id (INT)", "    name, email (UNQ)", "    hashed_password", "    role, company", "    created_at (TZ)"]),
        (0.36, 0.56, 0.27, 0.36, "DATASETS", "#EEF2FF", "#4338CA",
         ["PK  id (INT)", "FK  user_id -> users.id", "    name, file_path", "    cleaned_file_path", "    rows, status, quality"]),
        (0.71, 0.56, 0.27, 0.36, "DATASET_COLUMNS", "#EFF6FF", "#1D4ED8",
         ["PK  id (INT)", "FK  dataset_id -> ds.id", "    column_name", "    detected_type, role", "    missing, unique_cnt"]),
        (0.11, 0.06, 0.34, 0.32, "REPORTS", "#ECFDF5", "#059669",
         ["PK  id (INT)", "FK  user_id -> users.id", "FK  dataset_id -> datasets.id", "    title, report_path", "    status, created_at"]),
        (0.55, 0.06, 0.35, 0.32, "ANALYTICS_RESULTS", "#ECFEFF", "#0284C7",
         ["PK  id (INT)", "FK  dataset_id -> datasets.id", "    analysis_type", "    results_json (JSON)", "    created_at (TZ)"]),
    ]
    for x, y, w, h, title, fc, ec, fields in entities:
        hdr_h = 0.08
        ax.add_patch(Rectangle((x, y + h - hdr_h), w, hdr_h, fc=ec, ec=ec, lw=2.0))
        ax.add_patch(Rectangle((x, y), w, h - hdr_h, fc=fc, ec=ec, lw=2.0))
        ax.text(x + w / 2, y + h - hdr_h / 2, title, ha="center", va="center", fontsize=12.4, fontweight="bold", color="white")
        ax.text(x + 0.012, y + h - hdr_h - 0.016, "\n".join(fields), ha="left", va="top", fontsize=11.4, fontweight="medium",
                color="#0F172A", family="sans-serif", linespacing=1.30)

    _crows_foot_h(ax, 0.28, 0.36, 0.74, "1:N owns")
    _crows_foot_h(ax, 0.63, 0.71, 0.74, "1:N has")
    ax.plot([0.14, 0.14, 0.21], [0.56, 0.47, 0.47], color="#1E293B", lw=1.9)
    _crows_foot_v(ax, 0.21, 0.47, 0.21, 0.38, "1:N exports")
    ax.plot([0.44, 0.44, 0.37], [0.56, 0.47, 0.47], color="#1E293B", lw=1.9)
    _crows_foot_v(ax, 0.37, 0.47, 0.37, 0.38, "1:N reports")
    ax.plot([0.56, 0.56, 0.72], [0.56, 0.47, 0.47], color="#1E293B", lw=1.9)
    _crows_foot_v(ax, 0.72, 0.47, 0.72, 0.38, "1:N caches")

    ax.set_title("Crow's Foot Entity-Relationship (E-R) Diagram of InsightAI Schema", fontsize=14.8, fontweight="bold", color="#0F172A", pad=8)
    plt.tight_layout()
    fig.savefig(OUT / "fig7_er.png")
    plt.close(fig)


def make_fig_ml_pipeline():
    fig, ax = plt.subplots(figsize=(9.2, 6.6), dpi=240)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    _cylinder(ax, 0.02, 0.33, 0.17, 0.34, "Cleaned\nTransactional\nDataFrame\n(CSV / Mem)", fc="#F5F3FF", ec="#6D28D9", fs=11.4)

    tracks = [
        (0.69, "#EEF2FF", "#4338CA",
         "Track A: Time-Series Prep\nDaily Resample & Lag 1/7/14\n7d Mean, Fourier Terms",
         "XGBoost / Random Forest /\nLinear Reg / Moving Avg\n+ 90% Residual Intervals"),
        (0.39, "#EFF6FF", "#1D4ED8",
         "Track B: RFM Aggregation\nRecency, Frequency &\nMonetary + StandardScaler",
         "K-Means Clustering (k=5)\nVIP, Loyal, Potential,\nAt-Risk & Lost Cohorts"),
        (0.09, "#ECFEFF", "#0284C7",
         "Track C: Outlier Matrix\nDaily Revenue & Order\nDistribution Vectors",
         "Isolation Forest + Z-Score\n+ 1.5x IQR Cross-Check\nSeverity & % Deviation"),
    ]
    for y, fc, ec, left_txt, right_txt in tracks:
        _rbox(ax, 0.245, y, 0.265, 0.22, left_txt, fc=fc, ec=ec, fs=10.2, lw=1.9)
        _rbox(ax, 0.545, y, 0.245, 0.22, right_txt, fc=fc, ec=ec, fs=10.8, lw=1.9)
        _arrow(ax, 0.19, 0.50, 0.245, y + 0.11, "", lw=1.8)
        _arrow(ax, 0.510, y + 0.11, 0.545, y + 0.11, "", lw=1.8)
        _arrow(ax, 0.79, y + 0.11, 0.835, 0.50, "", lw=1.8)

    _rbox(ax, 0.835, 0.33, 0.148, 0.34, "AnalyticsResult\nPostgreSQL\nJSON & Live\nRecharts UI", fc="#ECFDF5", ec="#059669", fs=11.0, lw=2.1)

    ax.set_title("Machine Learning Feature Engineering & Multi-Track Pipeline", fontsize=14.6, fontweight="bold", color="#0F172A", pad=8)
    plt.tight_layout()
    fig.savefig(OUT / "fig_ml_pipeline.png")
    plt.close(fig)


def make_fig_ci_deploy():
    fig, ax = plt.subplots(figsize=(9.2, 6.6), dpi=240)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    _rbox(ax, 0.02, 0.57, 0.23, 0.29, "GitHub Repository\nhiral1609/InsightAI\nBranch: main", fc="#F5F3FF", ec="#6D28D9", fs=10.8, lw=1.9)
    _rbox(ax, 0.02, 0.11, 0.23, 0.29, "GitHub Actions CI\n- Pytest Suite (7/7)\n- Vitest Suite (4/4)\n- Ruff & Strict TSC", fc="#EEF2FF", ec="#4338CA", fs=10.8, lw=1.9)

    _rbox(ax, 0.34, 0.57, 0.30, 0.29, "Vercel Global Edge CDN\ninsight-ai-opal-five\nVite React 18 SPA", fc="#EFF6FF", ec="#1D4ED8", fs=11.0, lw=1.9)
    _rbox(ax, 0.34, 0.11, 0.30, 0.29, "Render Cloud Container\ninsightai-backend-xcbq\nDocker + FastAPI API", fc="#ECFEFF", ec="#0284C7", fs=10.8, lw=1.9)

    _cylinder(ax, 0.73, 0.56, 0.25, 0.30, "PostgreSQL 16 (SSL)\nSQLAlchemy 2.0\nSQLite Fallback (Dev)", fc="#ECFDF5", ec="#059669", fs=10.8)
    _rbox(ax, 0.73, 0.11, 0.25, 0.29, "Storage & Workers\nLocal / AWS S3\nRedis 7 + Celery", fc="#FFF7ED", ec="#C2410C", fs=10.8, lw=1.9)

    _arrow(ax, 0.135, 0.57, 0.135, 0.40, "Push Trigger", fs=10.4, lx_off=0.055)
    _arrow(ax, 0.25, 0.715, 0.34, 0.715, "Auto Deploy", fs=10.0, ly_off=0.036)
    _arrow(ax, 0.25, 0.255, 0.34, 0.255, "Docker Build", fs=10.0, ly_off=0.036)
    _arrow(ax, 0.49, 0.57, 0.49, 0.40, "HTTPS / CORS /health", fs=10.2, lx_off=-0.065)
    _arrow(ax, 0.64, 0.32, 0.73, 0.67, "SQL ORM", fs=10.2, lx_off=-0.015, ly_off=0.035)
    _arrow(ax, 0.64, 0.255, 0.73, 0.255, "Queue / I/O", fs=10.0, ly_off=-0.038)

    ax.set_title("DevOps CI/CD & Production Cloud Deployment Topology", fontsize=14.8, fontweight="bold", color="#0F172A", pad=8)
    plt.tight_layout()
    fig.savefig(OUT / "fig_ci_deploy.png")
    plt.close(fig)


def make_fig_rfm_results():
    segments = ["VIP\nCust.", "Loyal\nCust.", "Potential\nCust.", "At-Risk\nCust.", "Lost\nCust."]
    revenues_k = [1027.88, 610.80, 290.35, 211.08, 207.85]
    counts = [10, 18, 8, 18, 11]
    palette = ["#6D28D9", "#2563EB", "#10B981", "#F59E0B", "#EF4444"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.6, 5.2), dpi=240)
    bars1 = ax1.bar(segments, revenues_k, color=palette, width=0.58, edgecolor="#1E293B", linewidth=0.9)
    ax1.set_title("Revenue Contribution by RFM Cohort", fontsize=13.0, fontweight="bold", color="#0F172A")
    ax1.set_ylabel("Total Revenue ($ Thousands)", fontsize=11.5, fontweight="bold")
    ax1.tick_params(axis="x", labelsize=10.5)
    ax1.tick_params(axis="y", labelsize=10.5)
    ax1.grid(axis="y", linestyle="--", alpha=0.4)
    for b, val in zip(bars1, revenues_k):
        ax1.text(b.get_x() + b.get_width() / 2, val + 24, f"${val:,.0f}K", ha="center", va="bottom", fontsize=11.5, fontweight="bold")
    ax1.set_ylim(0, 1200)

    bars2 = ax2.bar(segments, counts, color=palette, width=0.58, edgecolor="#1E293B", linewidth=0.9)
    ax2.set_title("Customer Count Distribution (N = 65)", fontsize=13.0, fontweight="bold", color="#0F172A")
    ax2.set_ylabel("Number of Customers", fontsize=11.5, fontweight="bold")
    ax2.tick_params(axis="x", labelsize=10.5)
    ax2.tick_params(axis="y", labelsize=10.5)
    ax2.grid(axis="y", linestyle="--", alpha=0.4)
    for b, val in zip(bars2, counts):
        ax2.text(b.get_x() + b.get_width() / 2, val + 0.45, f"{val}", ha="center", va="bottom", fontsize=12.0, fontweight="bold")
    ax2.set_ylim(0, 22)

    plt.tight_layout()
    fig.savefig(OUT / "fig_rfm_results.png")
    plt.close(fig)


def make_fig_gantt():
    fig, ax = plt.subplots(figsize=(9.6, 6.2), dpi=240)
    tasks = [
        ("Phase 7: QA, Docker & Deploy", 13, 4, "#C2410C"),
        ("Phase 6: Warmup & UI Polish", 11, 3, "#059669"),
        ("Phase 5: Grounded AI & PDF", 9, 3, "#0284C7"),
        ("Phase 4: XGB, RFM & Anomaly", 6, 4, "#1D4ED8"),
        ("Phase 3: KPI Engine & Charts", 4, 3, "#4338CA"),
        ("Phase 2: Cleaner & Storage", 2, 3, "#6D28D9"),
        ("Phase 1: SRS, ER & JWT Auth", 1, 2.5, "#312E81"),
    ]
    for idx, (label, start_w, dur_w, col) in enumerate(tasks):
        ax.barh(idx, dur_w, left=start_w - 0.5, height=0.58, color=col, edgecolor="#0F172A", linewidth=1.1, alpha=0.92)
        ax.text(start_w - 0.5 + dur_w / 2, idx, f"W{int(start_w)}–W{int(start_w + dur_w - 0.5)}",
                ha="center", va="center", color="white", fontsize=10.8, fontweight="bold")
    ax.set_yticks(range(len(tasks)))
    ax.set_yticklabels([t[0] for t in tasks], fontsize=11.5, fontweight="bold", color="#0F172A")
    ax.set_xticks(range(1, 17))
    ax.set_xticklabels([f"W{w}" for w in range(1, 17)], fontsize=10.2, fontweight="bold")
    ax.set_xlim(0.3, 16.8)
    ax.set_xlabel("Academic Project Timeline (Weeks 1 – 16)", fontsize=12.0, fontweight="bold", color="#1E293B")
    ax.set_title("Project Planning & Iterative Delivery Gantt Chart (InsightAI)", fontsize=14.4, fontweight="bold", color="#0F172A", pad=10)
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
    print(f"Regenerated ALL 14 crisp larger-text diagrams in {OUT}")
