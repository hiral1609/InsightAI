from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle

OUT = Path(__file__).resolve().parent / "report_assets"
OUT.mkdir(parents=True, exist_ok=True)


def _box(ax, x, y, w, h, text, fc="#EEF2FF", ec="#4338CA", tc="#1E1B4B", fs=9, bold=True):
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.02,rounding_size=0.03",
        facecolor=fc, edgecolor=ec, linewidth=1.6,
    )
    ax.add_patch(patch)
    ax.text(
        x + w / 2, y + h / 2, text,
        ha="center", va="center", fontsize=fs,
        fontweight="bold" if bold else "normal", color=tc,
    )


def _arrow(ax, x1, y1, x2, y2, label="", color="#334155", fs=7.5):
    ax.annotate(
        "", xy=(x2, y2), xytext=(x1, y1),
        arrowprops=dict(arrowstyle="-|>", color=color, lw=1.4, shrinkA=2, shrinkB=2),
    )
    if label:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        ax.text(mx, my + 0.025, label, ha="center", va="bottom", fontsize=fs, color="#1E293B",
                bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.85))


def make_fig1_block():
    fig, ax = plt.subplots(figsize=(8.2, 4.2), dpi=200)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    _box(ax, 0.03, 0.58, 0.16, 0.24, "1. Ingestion\nCSV / XLS / XLSX\nUpload & Size Check", fc="#F5F3FF", ec="#6D28D9")
    _box(ax, 0.23, 0.58, 0.18, 0.24, "2. Auto-Cleaning\nDeduplicate, Currency\n& Role Detection", fc="#EEF2FF", ec="#4338CA")
    _box(ax, 0.45, 0.58, 0.18, 0.24, "3. Analytics Engine\nKPIs, Time-Series,\nProducts, Regions", fc="#EFF6FF", ec="#1D4ED8")
    _box(ax, 0.67, 0.58, 0.16, 0.24, "4. ML Suite\nXGBoost, K-Means,\nIsolation Forest", fc="#ECFEFF", ec="#0284C7")
    _box(ax, 0.86, 0.58, 0.12, 0.24, "5. Outputs\nDashboard,\nChat & PDF", fc="#ECFDF5", ec="#059669")

    _arrow(ax, 0.19, 0.70, 0.23, 0.70)
    _arrow(ax, 0.41, 0.70, 0.45, 0.70)
    _arrow(ax, 0.63, 0.70, 0.67, 0.70)
    _arrow(ax, 0.83, 0.70, 0.86, 0.70)

    _box(ax, 0.12, 0.14, 0.24, 0.22, "PostgreSQL + SQLAlchemy\nMetadata, Columns & Results", fc="#F8FAFC", ec="#475569", fs=8.5)
    _box(ax, 0.40, 0.14, 0.22, 0.22, "Local / AWS S3 Storage\nRaw & Cleaned Files + PDFs", fc="#F8FAFC", ec="#475569", fs=8.5)
    _box(ax, 0.66, 0.14, 0.24, 0.22, "Celery + Redis / LLM Fallback\nAsync Jobs & Grounded Insights", fc="#F8FAFC", ec="#475569", fs=8.5)

    _arrow(ax, 0.32, 0.58, 0.24, 0.36)
    _arrow(ax, 0.54, 0.58, 0.51, 0.36)
    _arrow(ax, 0.75, 0.58, 0.78, 0.36)

    ax.set_title("Block Diagram of InsightAI End-to-End Pipeline", fontsize=11, fontweight="bold", color="#0F172A", pad=8)
    plt.tight_layout()
    fig.savefig(OUT / "fig1_block_diagram.png")
    plt.close(fig)


def make_fig2_usecase():
    fig, ax = plt.subplots(figsize=(8.0, 4.6), dpi=200)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    # System boundary
    boundary = FancyBboxPatch((0.24, 0.06), 0.54, 0.86, boxstyle="round,pad=0.01", fc="#FAFAFF", ec="#4338CA", lw=1.6)
    ax.add_patch(boundary)
    ax.text(0.51, 0.89, "InsightAI Platform", ha="center", va="center", fontsize=10.5, fontweight="bold", color="#312E81")

    use_cases = [
        (0.51, 0.78, "Register / JWT Login"),
        (0.51, 0.66, "Upload CSV / Excel & Map Schema"),
        (0.51, 0.54, "Explore Interactive BI Dashboard"),
        (0.51, 0.42, "Run Sales Forecast & RFM Clustering"),
        (0.51, 0.30, "Detect Anomalies & Query Ask InsightAI"),
        (0.51, 0.18, "Generate & Download PDF Reports"),
    ]
    for cx, cy, label in use_cases:
        _box(ax, cx - 0.20, cy - 0.045, 0.40, 0.09, label, fc="#EEF2FF", ec="#6366F1", fs=8.5)

    # Actors
    _box(ax, 0.03, 0.55, 0.14, 0.14, "Business User\n/ Analyst", fc="#F5F3FF", ec="#6D28D9", fs=8.5)
    _box(ax, 0.03, 0.24, 0.14, 0.14, "Admin User", fc="#EFF6FF", ec="#1D4ED8", fs=8.5)
    _box(ax, 0.83, 0.40, 0.14, 0.18, "ML / LLM\n& Storage\nServices", fc="#ECFDF5", ec="#059669", fs=8.5)

    for _, cy, _ in use_cases:
        ax.plot([0.17, 0.31], [0.62, cy], color="#64748B", lw=1.0)
    ax.plot([0.17, 0.31], [0.31, 0.78], color="#94A3B8", lw=0.9, ls="--")
    for cy in (0.66, 0.42, 0.30, 0.18):
        ax.plot([0.71, 0.83], [cy, 0.49], color="#059669", lw=1.0, ls=":")

    ax.set_title("Use Case Diagram of InsightAI", fontsize=11, fontweight="bold", color="#0F172A", pad=6)
    plt.tight_layout()
    fig.savefig(OUT / "fig2_usecase.png")
    plt.close(fig)


def make_fig3_architecture():
    fig, ax = plt.subplots(figsize=(8.2, 4.6), dpi=200)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    _box(ax, 0.05, 0.78, 0.90, 0.16, "Presentation Tier (Vercel): React 18 + TypeScript + Vite + Tailwind CSS + Recharts\nLanding | Auth | Dashboard | Upload | Forecast | Segmentation | Anomalies | Ask InsightAI | Reports", fc="#F5F3FF", ec="#6D28D9", fs=8.5)
    _box(ax, 0.05, 0.54, 0.90, 0.15, "API & Security Tier (Render / FastAPI): REST Routers, Pydantic Validation, JWT Auth, CORS, Rate Limiter", fc="#EEF2FF", ec="#4338CA", fs=8.5)
    _box(ax, 0.05, 0.29, 0.28, 0.16, "Data Processing\nPandas Cleaning, Currency\n& Role Auto-Detection", fc="#EFF6FF", ec="#1D4ED8", fs=8)
    _box(ax, 0.36, 0.29, 0.28, 0.16, "Analytics & ML Engine\nKPIs, XGBoost, RF, K-Means,\nIsolation Forest", fc="#ECFEFF", ec="#0284C7", fs=8)
    _box(ax, 0.67, 0.29, 0.28, 0.16, "AI & Reporting\nGrounded LLM / Rule Engine,\nReportLab + Matplotlib PDF", fc="#F0FDF4", ec="#059669", fs=8)
    _box(ax, 0.05, 0.06, 0.42, 0.14, "PostgreSQL 16 + SQLAlchemy ORM + Alembic", fc="#F8FAFC", ec="#475569", fs=8.5)
    _box(ax, 0.53, 0.06, 0.42, 0.14, "Celery + Redis Queue & Local / AWS S3 Storage", fc="#F8FAFC", ec="#475569", fs=8.5)

    _arrow(ax, 0.50, 0.78, 0.50, 0.69, "HTTPS REST / JSON + JWT")
    _arrow(ax, 0.19, 0.54, 0.19, 0.45)
    _arrow(ax, 0.50, 0.54, 0.50, 0.45)
    _arrow(ax, 0.81, 0.54, 0.81, 0.45)
    _arrow(ax, 0.26, 0.29, 0.26, 0.20)
    _arrow(ax, 0.74, 0.29, 0.74, 0.20)

    ax.set_title("Multi-Tier Technical Architecture of InsightAI", fontsize=11, fontweight="bold", color="#0F172A", pad=6)
    plt.tight_layout()
    fig.savefig(OUT / "fig3_architecture.png")
    plt.close(fig)


def make_fig4_sequence():
    fig, ax = plt.subplots(figsize=(8.2, 4.4), dpi=200)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    actors = [("User / React", 0.12), ("FastAPI API", 0.37), ("Processor & ML", 0.63), ("PostgreSQL / Storage", 0.88)]
    for name, x in actors:
        _box(ax, x - 0.10, 0.84, 0.20, 0.10, name, fc="#EEF2FF", ec="#4338CA", fs=8.2)
        ax.plot([x, x], [0.06, 0.84], color="#94A3B8", ls="--", lw=1.1)

    steps = [
        (0.75, 0.12, 0.37, "1. POST /api/datasets/upload (JWT + CSV/XLSX)"),
        (0.64, 0.37, 0.63, "2. Validate, Clean & Detect Column Roles"),
        (0.53, 0.63, 0.88, "3. Store Raw/Cleaned Files & Schema Metadata"),
        (0.42, 0.37, 0.63, "4. Run KPIs, Forecast, RFM & Anomalies"),
        (0.31, 0.63, 0.88, "5. Persist AnalyticsResult JSON (Completed)"),
        (0.20, 0.37, 0.12, "6. Return Dataset Status & Quality Report"),
        (0.10, 0.12, 0.37, "7. GET /api/analytics/{id}/overview -> Render Charts"),
    ]
    for y, x1, x2, lbl in steps:
        _arrow(ax, x1, y, x2, y, lbl, color="#4338CA", fs=7.5)

    ax.set_title("Sequence Diagram: Dataset Upload, Cleaning, ML Analysis & Dashboard", fontsize=11, fontweight="bold", color="#0F172A", pad=6)
    plt.tight_layout()
    fig.savefig(OUT / "fig4_sequence.png")
    plt.close(fig)


def make_fig5_class():
    fig, ax = plt.subplots(figsize=(8.2, 4.5), dpi=200)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    _box(ax, 0.04, 0.62, 0.28, 0.30, "DataProcessor\n----------------\n+ validate_filename()\n+ read_dataframe_from_bytes()\n+ detect_column_type_and_role()\n+ process_and_clean_dataset()", fc="#F5F3FF", ec="#6D28D9", fs=7.5)
    _box(ax, 0.36, 0.62, 0.28, 0.30, "AnalyticsEngine\n----------------\n+ apply_filters()\n+ compute_overview()\n+ revenue_over_time()\n+ product_performance()\n+ customer_analytics()", fc="#EEF2FF", ec="#4338CA", fs=7.5)
    _box(ax, 0.68, 0.62, 0.28, 0.30, "StorageService\n----------------\n+ save_bytes()\n+ read_bytes()\n+ ensure_local_copy()\n+ delete_file()", fc="#EFF6FF", ec="#1D4ED8", fs=7.5)

    _box(ax, 0.04, 0.14, 0.28, 0.30, "MLPipeline\n----------------\n+ forecast_sales()\n+ segment_customers()\n+ detect_anomalies()", fc="#ECFEFF", ec="#0284C7", fs=7.5)
    _box(ax, 0.36, 0.14, 0.28, 0.30, "LLMInsightsService\n----------------\n+ compute_grounded_context()\n+ generate_business_insights()\n+ answer_analytics_question()", fc="#ECFDF5", ec="#059669", fs=7.5)
    _box(ax, 0.68, 0.14, 0.28, 0.30, "ReportGenerator\n----------------\n+ _make_trend_chart()\n+ _make_products_chart()\n+ generate_pdf_report()", fc="#FFF7ED", ec="#C2410C", fs=7.5)

    _arrow(ax, 0.32, 0.77, 0.36, 0.77)
    _arrow(ax, 0.50, 0.62, 0.50, 0.44)
    _arrow(ax, 0.32, 0.29, 0.36, 0.29)
    _arrow(ax, 0.64, 0.29, 0.68, 0.29)

    ax.set_title("Class & Service Module Diagram of InsightAI", fontsize=11, fontweight="bold", color="#0F172A", pad=6)
    plt.tight_layout()
    fig.savefig(OUT / "fig5_class.png")
    plt.close(fig)


def make_fig6_dfd():
    fig, ax = plt.subplots(figsize=(8.2, 4.2), dpi=200)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    _box(ax, 0.04, 0.42, 0.16, 0.18, "External Entity:\nBusiness User", fc="#F5F3FF", ec="#6D28D9", fs=8.5)
    _box(ax, 0.29, 0.66, 0.20, 0.18, "1.0 Auth &\nDataset Upload", fc="#EEF2FF", ec="#4338CA", fs=8.5)
    _box(ax, 0.29, 0.18, 0.20, 0.18, "2.0 Data Cleaning\n& Role Mapping", fc="#EFF6FF", ec="#1D4ED8", fs=8.5)
    _box(ax, 0.57, 0.66, 0.20, 0.18, "3.0 KPI Analytics\n& ML Prediction", fc="#ECFEFF", ec="#0284C7", fs=8.5)
    _box(ax, 0.57, 0.18, 0.20, 0.18, "4.0 Ask InsightAI\n& PDF Reports", fc="#ECFDF5", ec="#059669", fs=8.5)
    _box(ax, 0.83, 0.42, 0.14, 0.18, "D1: PostgreSQL\nD2: File Store", fc="#F8FAFC", ec="#475569", fs=8)

    _arrow(ax, 0.20, 0.55, 0.29, 0.72, "File / Creds", fs=7)
    _arrow(ax, 0.39, 0.66, 0.39, 0.36, "Raw Data", fs=7)
    _arrow(ax, 0.49, 0.27, 0.57, 0.72, "Cleaned DF", fs=7)
    _arrow(ax, 0.67, 0.66, 0.67, 0.36, "Stats & ML", fs=7)
    _arrow(ax, 0.77, 0.75, 0.83, 0.55)
    _arrow(ax, 0.77, 0.27, 0.83, 0.46)
    _arrow(ax, 0.57, 0.24, 0.20, 0.45, "Charts / PDF", fs=7)

    ax.set_title("Data Flow Diagram (Level 1) of InsightAI", fontsize=11, fontweight="bold", color="#0F172A", pad=6)
    plt.tight_layout()
    fig.savefig(OUT / "fig6_dfd.png")
    plt.close(fig)


def make_fig7_er():
    fig, ax = plt.subplots(figsize=(8.2, 4.5), dpi=200)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    _box(ax, 0.04, 0.56, 0.24, 0.34, "USERS\n--------\nPK id (int)\nname, email (unique)\nhashed_password\nrole, company\ncreated_at", fc="#F5F3FF", ec="#6D28D9", fs=7.5)
    _box(ax, 0.38, 0.56, 0.26, 0.34, "DATASETS\n--------\nPK id (int)\nFK user_id -> users.id\nname, original_filename\nfile_path, cleaned_file_path\nrow_count, status, quality_report", fc="#EEF2FF", ec="#4338CA", fs=7.5)
    _box(ax, 0.72, 0.56, 0.24, 0.34, "DATASET_COLUMNS\n--------\nPK id (int)\nFK dataset_id -> datasets.id\ncolumn_name\ndetected_type, detected_role\nmissing_count, unique_count", fc="#EFF6FF", ec="#1D4ED8", fs=7.5)
    _box(ax, 0.20, 0.08, 0.26, 0.30, "REPORTS\n--------\nPK id (int)\nFK user_id -> users.id\nFK dataset_id -> datasets.id\ntitle, report_path, status\ncreated_at", fc="#ECFDF5", ec="#059669", fs=7.5)
    _box(ax, 0.56, 0.08, 0.28, 0.30, "ANALYTICS_RESULTS\n--------\nPK id (int)\nFK dataset_id -> datasets.id\nanalysis_type\nresults_json (JSON)\ncreated_at", fc="#ECFEFF", ec="#0284C7", fs=7.5)

    _arrow(ax, 0.28, 0.73, 0.38, 0.73, "1 : N")
    _arrow(ax, 0.64, 0.73, 0.72, 0.73, "1 : N")
    _arrow(ax, 0.16, 0.56, 0.28, 0.38, "1 : N")
    _arrow(ax, 0.48, 0.56, 0.38, 0.38, "1 : N")
    _arrow(ax, 0.54, 0.56, 0.68, 0.38, "1 : N")

    ax.set_title("Entity-Relationship (E-R) Diagram of InsightAI PostgreSQL Schema", fontsize=11, fontweight="bold", color="#0F172A", pad=6)
    plt.tight_layout()
    fig.savefig(OUT / "fig7_er.png")
    plt.close(fig)




def make_fig3b_frontend_arch():
    fig, ax = plt.subplots(figsize=(8.2, 4.3), dpi=200)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    _box(ax, 0.04, 0.72, 0.92, 0.19,
         "React 18 SPA Shell + BrowserRouter + React.lazy() Route Code-Splitting\n"
         "AuthGuard | Sidebar Navigation | DatasetContext Selector | Theme Toggle (Obsidian Dark / Daylight)",
         fc="#F5F3FF", ec="#6D28D9", fs=8.5)

    _box(ax, 0.04, 0.44, 0.28, 0.21,
         "Global Context Providers\n- AuthContext (JWT, Profile)\n- DatasetProvider (Active ID)\n- Theme & Toast Contexts",
         fc="#EEF2FF", ec="#4338CA", fs=7.8)
    _box(ax, 0.36, 0.44, 0.28, 0.21,
         "Feature Pages (9 Modules)\nLanding | Auth | Dashboard | Upload\nForecasting | Segmentation | Anomalies\nAsk InsightAI | Reports | History",
         fc="#EFF6FF", ec="#1D4ED8", fs=7.8)
    _box(ax, 0.68, 0.44, 0.28, 0.21,
         "Visualization & UX Layer\n- Recharts (Line, Bar, Scatter, Pie)\n- KPI Cards & Period Deltas\n- Filter Bar & Cold-Start Warmup",
         fc="#ECFEFF", ec="#0284C7", fs=7.8)

    _box(ax, 0.14, 0.12, 0.72, 0.22,
         "Centralized Axios API Client (src/api/client.ts)\n"
         "Bearer JWT Request Interceptor | 401 Session Redirect | Cold-Start Ping (/health)\n"
         "Endpoints: /api/auth/* | /api/datasets/* | /api/analytics/* | /api/forecast/* | /api/chat/* | /api/reports/*",
         fc="#ECFDF5", ec="#059669", fs=8.0)

    _arrow(ax, 0.18, 0.72, 0.18, 0.65)
    _arrow(ax, 0.50, 0.72, 0.50, 0.65)
    _arrow(ax, 0.82, 0.72, 0.82, 0.65)
    _arrow(ax, 0.50, 0.44, 0.50, 0.34, "Typed JSON Promises")
    _arrow(ax, 0.24, 0.44, 0.32, 0.34, "JWT Header")

    ax.set_title("Frontend React Component, Context & API Client Architecture", fontsize=11, fontweight="bold", color="#0F172A", pad=6)
    plt.tight_layout()
    fig.savefig(OUT / "fig3b_frontend_arch.png")
    plt.close(fig)


def make_fig4b_sequence_chat_pdf():
    fig, ax = plt.subplots(figsize=(8.2, 4.4), dpi=200)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    actors = [("Business User", 0.10), ("React UI", 0.30), ("FastAPI Router", 0.52), ("Analytics / LLM", 0.73), ("ReportLab / FS", 0.91)]
    for name, x in actors:
        _box(ax, x - 0.08, 0.84, 0.16, 0.10, name, fc="#EEF2FF", ec="#4338CA", fs=8)
        ax.plot([x, x], [0.10, 0.84], linestyle="--", color="#94A3B8", lw=1.1)

    steps = [
        (0.75, 0.10, 0.30, "1. Submit natural-language query", "#6D28D9"),
        (0.67, 0.30, 0.52, "2. POST /api/chat/{id} + JWT", "#4338CA"),
        (0.59, 0.52, 0.73, "3. Compute grounded Pandas summary", "#0284C7"),
        (0.51, 0.73, 0.52, "4. Return cited metrics & chart payload", "#059669"),
        (0.43, 0.52, 0.30, "5. JSON answer + inline visualization", "#4338CA"),
        (0.32, 0.10, 0.30, "6. Click Generate Executive PDF", "#6D28D9"),
        (0.24, 0.30, 0.52, "7. POST /api/reports/{id}", "#4338CA"),
        (0.16, 0.52, 0.91, "8. Render charts + build PDF binary", "#C2410C"),
    ]
    for y, x1, x2, label, col in steps:
        _arrow(ax, x1, y, x2, y, label, color=col, fs=7.3)

    ax.set_title("Sequence Diagram: Grounded Ask InsightAI & Executive PDF Generation", fontsize=11, fontweight="bold", color="#0F172A", pad=6)
    plt.tight_layout()
    fig.savefig(OUT / "fig4b_sequence_chat_pdf.png")
    plt.close(fig)


def make_fig6a_dfd_level0():
    fig, ax = plt.subplots(figsize=(8.2, 3.6), dpi=200)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    _box(ax, 0.04, 0.36, 0.20, 0.28, "Business Analyst /\nExecutive User\n(External Entity)", fc="#F5F3FF", ec="#6D28D9", fs=8.5)
    _box(ax, 0.38, 0.30, 0.24, 0.40, "0.0\nInsightAI\nBusiness Intelligence\n& ML Platform", fc="#EEF2FF", ec="#4338CA", fs=9.5)
    _box(ax, 0.76, 0.58, 0.20, 0.22, "PostgreSQL\nMetadata & Results", fc="#EFF6FF", ec="#1D4ED8", fs=8)
    _box(ax, 0.76, 0.20, 0.20, 0.22, "Local / S3 Storage\n& Optional LLM API", fc="#ECFDF5", ec="#059669", fs=8)

    _arrow(ax, 0.24, 0.56, 0.38, 0.56, "CSV/XLSX + Queries", fs=7.5)
    _arrow(ax, 0.38, 0.42, 0.24, 0.42, "KPIs, ML & PDF", fs=7.5)
    _arrow(ax, 0.62, 0.56, 0.76, 0.68, "SQL CRUD", fs=7.5)
    _arrow(ax, 0.62, 0.42, 0.76, 0.31, "Artifacts / Prompts", fs=7.5)

    ax.set_title("Context-Level Data Flow Diagram (Level 0 DFD) of InsightAI", fontsize=11, fontweight="bold", color="#0F172A", pad=6)
    plt.tight_layout()
    fig.savefig(OUT / "fig6a_dfd_level0.png")
    plt.close(fig)


def make_fig_ml_pipeline():
    fig, ax = plt.subplots(figsize=(8.2, 4.4), dpi=200)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    _box(ax, 0.03, 0.35, 0.17, 0.30, "Cleaned\nTransactional\nDataFrame", fc="#F5F3FF", ec="#6D28D9", fs=8.5)
    _box(ax, 0.24, 0.66, 0.24, 0.24, "Track A: Time-Series Prep\nDaily Resample, Lag-1/7/14,\nRolling Mean & Fourier Sin/Cos", fc="#EEF2FF", ec="#4338CA", fs=7.8)
    _box(ax, 0.24, 0.38, 0.24, 0.22, "Track B: RFM Aggregation\nCustomer Recency, Frequency,\nMonetary + StandardScaler", fc="#EFF6FF", ec="#1D4ED8", fs=7.8)
    _box(ax, 0.24, 0.10, 0.24, 0.22, "Track C: Outlier Matrix\nDaily Revenue & Order Count\nFeature Vectors", fc="#ECFEFF", ec="#0284C7", fs=7.8)

    _box(ax, 0.53, 0.66, 0.23, 0.24, "XGBoost / Random Forest\nLinear Reg / Moving Avg\n+ 90% Residual Intervals", fc="#EEF2FF", ec="#4338CA", fs=7.8)
    _box(ax, 0.53, 0.38, 0.23, 0.22, "K-Means Clustering (k=5)\nWeighted Centroid Ranking:\nVIP, Loyal, Potential, At-Risk, Lost", fc="#EFF6FF", ec="#1D4ED8", fs=7.8)
    _box(ax, 0.53, 0.10, 0.23, 0.22, "Isolation Forest + Z-Score\n+ 1.5x IQR Verification\nSeverity Scoring & Flags", fc="#ECFEFF", ec="#0284C7", fs=7.8)

    _box(ax, 0.80, 0.35, 0.17, 0.30, "AnalyticsResult\nJSON Cache &\nInteractive UI", fc="#ECFDF5", ec="#059669", fs=8.5)

    for y in [0.78, 0.49, 0.21]:
        _arrow(ax, 0.20, 0.50, 0.24, y)
        _arrow(ax, 0.48, y, 0.53, y)
        _arrow(ax, 0.76, y, 0.80, 0.50)

    ax.set_title("Machine Learning Feature Engineering & Inference Pipeline", fontsize=11, fontweight="bold", color="#0F172A", pad=6)
    plt.tight_layout()
    fig.savefig(OUT / "fig_ml_pipeline.png")
    plt.close(fig)


def make_fig_ci_deploy():
    fig, ax = plt.subplots(figsize=(8.2, 4.1), dpi=200)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    _box(ax, 0.04, 0.55, 0.22, 0.28, "GitHub Repository\nhiral1609/InsightAI\nBranch: main", fc="#F5F3FF", ec="#6D28D9", fs=8.2)
    _box(ax, 0.04, 0.16, 0.22, 0.28, "GitHub Actions CI\n- Backend Pytest + Ruff\n- Frontend Vitest + TSC", fc="#EEF2FF", ec="#4338CA", fs=8.0)

    _box(ax, 0.37, 0.58, 0.26, 0.26, "Vercel Global Edge CDN\ninsight-ai-opal-five.vercel.app\nVite React SPA + vercel.json", fc="#EFF6FF", ec="#1D4ED8", fs=8.0)
    _box(ax, 0.37, 0.16, 0.26, 0.26, "Render Cloud Container\ninsightai-backend-xcbq.onrender.com\nDocker + Uvicorn + FastAPI", fc="#ECFEFF", ec="#0284C7", fs=8.0)

    _box(ax, 0.73, 0.58, 0.23, 0.26, "Cloud / Managed DB\nPostgreSQL 16 (SSL)\nSQLite Fallback (Dev)", fc="#ECFDF5", ec="#059669", fs=8.0)
    _box(ax, 0.73, 0.16, 0.23, 0.26, "Storage & Background\nLocal / AWS S3 Artifacts\nRedis + Celery Worker", fc="#FFF7ED", ec="#C2410C", fs=8.0)

    _arrow(ax, 0.15, 0.55, 0.15, 0.44, "Trigger")
    _arrow(ax, 0.26, 0.70, 0.37, 0.70, "Auto Deploy")
    _arrow(ax, 0.26, 0.29, 0.37, 0.29, "Docker Build")
    _arrow(ax, 0.50, 0.58, 0.50, 0.42, "HTTPS / CORS")
    _arrow(ax, 0.63, 0.34, 0.73, 0.68, "ORM")
    _arrow(ax, 0.63, 0.26, 0.73, 0.26, "I/O")

    ax.set_title("DevOps CI/CD & Production Cloud Deployment Topology", fontsize=11, fontweight="bold", color="#0F172A", pad=6)
    plt.tight_layout()
    fig.savefig(OUT / "fig_ci_deploy.png")
    plt.close(fig)


def make_fig_rfm_results():
    segments = ["VIP\nCustomers", "Loyal\nCustomers", "Potential\nCustomers", "At-Risk\nCustomers", "Lost\nCustomers"]
    revenues_k = [1027.88, 610.80, 290.35, 211.08, 207.85]
    counts = [10, 18, 8, 18, 11]
    palette = ["#6D28D9", "#2563EB", "#10B981", "#F59E0B", "#EF4444"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.4, 3.6), dpi=200)
    bars1 = ax1.bar(segments, revenues_k, color=palette, width=0.58, edgecolor="#1E293B", linewidth=0.6)
    ax1.set_title("Revenue Contribution by RFM Cohort", fontsize=10, fontweight="bold", color="#0F172A")
    ax1.set_ylabel("Total Revenue ($ Thousands)", fontsize=8.5)
    ax1.tick_params(axis="x", labelsize=7.5)
    ax1.grid(axis="y", linestyle="--", alpha=0.4)
    for b, val in zip(bars1, revenues_k):
        ax1.text(b.get_x() + b.get_width() / 2, val + 22, f"${val:,.0f}K", ha="center", va="bottom", fontsize=7.5, fontweight="bold")
    ax1.set_ylim(0, 1180)

    bars2 = ax2.bar(segments, counts, color=palette, width=0.58, edgecolor="#1E293B", linewidth=0.6)
    ax2.set_title("Customer Count Distribution (N = 65)", fontsize=10, fontweight="bold", color="#0F172A")
    ax2.set_ylabel("Number of Customers", fontsize=8.5)
    ax2.tick_params(axis="x", labelsize=7.5)
    ax2.grid(axis="y", linestyle="--", alpha=0.4)
    for b, val in zip(bars2, counts):
        ax2.text(b.get_x() + b.get_width() / 2, val + 0.4, f"{val}", ha="center", va="bottom", fontsize=7.5, fontweight="bold")
    ax2.set_ylim(0, 22)

    plt.tight_layout()
    fig.savefig(OUT / "fig_rfm_results.png")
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
    print("Generated all 13 architecture/ML diagrams in", OUT)
