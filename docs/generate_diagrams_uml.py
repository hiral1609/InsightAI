from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse, FancyBboxPatch, Polygon, Rectangle

OUT = Path(__file__).resolve().parent / "report_assets"
OUT.mkdir(parents=True, exist_ok=True)

plt.rcParams["font.sans-serif"] = ["DejaVu Sans", "Arial"]


def _rbox(ax, x, y, w, h, text="", fc="#EEF2FF", ec="#3730A3", tc="#0F172A", fs=11.5, bold=True, lw=1.9, pad=0.012):
    patch = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad={pad},rounding_size=0.018",
                           facecolor=fc, edgecolor=ec, linewidth=lw)
    ax.add_patch(patch)
    if text:
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs,
                fontweight="bold" if bold else "normal", color=tc, linespacing=1.28)


def _arrow(ax, x1, y1, x2, y2, label="", color="#1E293B", fs=10.8, ls="-", lw=1.7, ly_off=0.014, lx_off=0.0):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>,head_width=0.34,head_length=0.58",
                                color=color, lw=lw, linestyle=ls))
    if label:
        mx, my = (x1 + x2) / 2 + lx_off, (y1 + y2) / 2 + ly_off
        ax.text(mx, my, label, ha="center", va="center", fontsize=fs, fontweight="bold", color="#0F172A",
                bbox=dict(boxstyle="round,pad=0.14", fc="white", ec="#CBD5E1", lw=0.6))


def _line(ax, x1, y1, x2, y2, label="", color="#334155", fs=10.5, ls="-", lw=1.5):
    ax.plot([x1, x2], [y1, y2], color=color, lw=lw, linestyle=ls)
    if label:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2 + 0.018
        ax.text(mx, my, label, ha="center", va="bottom", fontsize=fs, color="#1E293B",
                bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.9))


def _stick_actor(ax, cx, cy, label, scale=1.05, col="#312E81"):
    head = Circle((cx, cy + 0.040 * scale), 0.023 * scale, fc="#F5F3FF", ec=col, lw=2.1)
    ax.add_patch(head)
    ax.plot([cx, cx], [cy + 0.017 * scale, cy - 0.036 * scale], color=col, lw=2.2)
    ax.plot([cx - 0.027 * scale, cx + 0.027 * scale], [cy - 0.004 * scale, cy - 0.004 * scale], color=col, lw=2.2)
    ax.plot([cx, cx - 0.024 * scale], [cy - 0.036 * scale, cy - 0.075 * scale], color=col, lw=2.2)
    ax.plot([cx, cx + 0.024 * scale], [cy - 0.036 * scale, cy - 0.075 * scale], color=col, lw=2.2)
    ax.text(cx, cy - 0.088 * scale, label, ha="center", va="top", fontsize=11.8, fontweight="bold", color=col, linespacing=1.15)


def _cylinder(ax, x, y, w, h, text, fc="#ECFEFF", ec="#0284C7", fs=11.0):
    ry = h * 0.14
    body = Rectangle((x, y + ry), w, h - 2 * ry, facecolor=fc, edgecolor="none")
    ax.add_patch(body)
    ax.plot([x, x], [y + ry, y + h - ry], color=ec, lw=1.9)
    ax.plot([x + w, x + w], [y + ry, y + h - ry], color=ec, lw=1.9)
    top = Ellipse((x + w / 2, y + h - ry), w, 2 * ry, fc=fc, ec=ec, lw=1.9)
    bot = Ellipse((x + w / 2, y + ry), w, 2 * ry, fc=fc, ec=ec, lw=1.9)
    ax.add_patch(bot)
    ax.add_patch(Rectangle((x + 0.002, y + ry), w - 0.004, h - 2 * ry, fc=fc, ec="none"))
    ax.add_patch(top)
    ax.text(x + w / 2, y + h * 0.44, text, ha="center", va="center", fontsize=fs, fontweight="bold", color="#0F172A", linespacing=1.25)


def make_fig1_block():
    fig, ax = plt.subplots(figsize=(9.6, 6.4), dpi=240)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    _rbox(ax, 0.02, 0.56, 0.18, 0.31, "", fc="#F5F3FF", ec="#6D28D9", lw=2.0)
    ax.text(0.11, 0.825, "1. INGESTION", ha="center", va="center", fontsize=11.2, fontweight="bold", color="#4C1D95")
    _rbox(ax, 0.035, 0.70, 0.15, 0.085, "CSV / XLS / XLSX\n(<= 50 MB)", fc="white", ec="#7C3AED", fs=10.0, lw=1.3, pad=0.004)
    _rbox(ax, 0.035, 0.585, 0.15, 0.085, "JWT Auth &\nSize Guard", fc="white", ec="#7C3AED", fs=10.0, lw=1.3, pad=0.004)

    _rbox(ax, 0.22, 0.56, 0.18, 0.31, "", fc="#EEF2FF", ec="#4338CA", lw=2.0)
    ax.text(0.31, 0.825, "2. DATA HYGIENE", ha="center", va="center", fontsize=11.2, fontweight="bold", color="#312E81")
    _rbox(ax, 0.235, 0.70, 0.15, 0.085, "Deduplicate &\nDate Parser", fc="white", ec="#4F46E5", fs=10.0, lw=1.3, pad=0.004)
    _rbox(ax, 0.235, 0.585, 0.15, 0.085, "9-Role Inference\n& Quality %", fc="white", ec="#4F46E5", fs=10.0, lw=1.3, pad=0.004)

    _rbox(ax, 0.42, 0.56, 0.18, 0.31, "", fc="#EFF6FF", ec="#1D4ED8", lw=2.0)
    ax.text(0.51, 0.825, "3. ANALYTICS", ha="center", va="center", fontsize=11.2, fontweight="bold", color="#1E3A8A")
    _rbox(ax, 0.435, 0.70, 0.15, 0.085, "6 Executive KPIs\n& Growth Deltas", fc="white", ec="#2563EB", fs=10.0, lw=1.3, pad=0.004)
    _rbox(ax, 0.435, 0.585, 0.15, 0.085, "Date / Category\nRegion Slicing", fc="white", ec="#2563EB", fs=10.0, lw=1.3, pad=0.004)

    _rbox(ax, 0.62, 0.56, 0.18, 0.31, "", fc="#ECFEFF", ec="#0284C7", lw=2.0)
    ax.text(0.71, 0.825, "4. ML ENGINE", ha="center", va="center", fontsize=11.2, fontweight="bold", color="#0C4A6E")
    _rbox(ax, 0.635, 0.70, 0.15, 0.085, "XGB / RF / LR\nForecasts (90% CI)", fc="white", ec="#0284C7", fs=9.6, lw=1.3, pad=0.004)
    _rbox(ax, 0.635, 0.585, 0.15, 0.085, "K-Means RFM &\nIsoForest", fc="white", ec="#0284C7", fs=9.8, lw=1.3, pad=0.004)

    _rbox(ax, 0.82, 0.56, 0.16, 0.31, "", fc="#ECFDF5", ec="#059669", lw=2.0)
    ax.text(0.90, 0.825, "5. OUTPUTS", ha="center", va="center", fontsize=11.2, fontweight="bold", color="#065F46")
    _rbox(ax, 0.835, 0.70, 0.13, 0.085, "Recharts UI &\nAsk InsightAI", fc="white", ec="#059669", fs=9.6, lw=1.3, pad=0.004)
    _rbox(ax, 0.835, 0.585, 0.13, 0.085, "ReportLab\nPDF Export", fc="white", ec="#059669", fs=9.8, lw=1.3, pad=0.004)

    _cylinder(ax, 0.49, 0.12, 0.31, 0.24, "PostgreSQL 16 +\nFile Store (Local / S3)", fc="#F8FAFC", ec="#475569", fs=11.2)
    _rbox(ax, 0.12, 0.14, 0.30, 0.20, "Manual Column Override\n(PATCH /reanalyze)", fc="#FEF3C7", ec="#D97706", tc="#78350F", fs=11.0)

    _arrow(ax, 0.20, 0.72, 0.22, 0.72, "", fs=10.2)
    _arrow(ax, 0.40, 0.72, 0.42, 0.72, "", fs=10.2)
    _arrow(ax, 0.60, 0.72, 0.62, 0.72, "", fs=10.2)
    _arrow(ax, 0.80, 0.72, 0.82, 0.72, "", fs=10.2)

    _arrow(ax, 0.56, 0.56, 0.56, 0.36, "Persist", fs=10.5, lx_off=-0.055)
    _arrow(ax, 0.71, 0.56, 0.71, 0.36, "Cache", fs=10.5, lx_off=0.05)
    _arrow(ax, 0.27, 0.34, 0.27, 0.56, "Role Override", color="#D97706", fs=10.5, lx_off=-0.075)

    ax.set_title("End-to-End System Flow Block Diagram of InsightAI", fontsize=14.8, fontweight="bold", color="#0F172A", pad=8)
    plt.tight_layout()
    fig.savefig(OUT / "fig1_block_diagram.png")
    plt.close(fig)


def make_fig2_usecase():
    fig, ax = plt.subplots(figsize=(9.2, 6.7), dpi=240)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    sys_box = Rectangle((0.20, 0.05), 0.60, 0.90, fc="#F8FAFC", ec="#1E1B4B", lw=2.3)
    ax.add_patch(sys_box)
    ax.text(0.50, 0.92, "<<system>> InsightAI BI Platform", ha="center", va="center", fontsize=13.5, fontweight="bold", color="#1E1B4B")

    _stick_actor(ax, 0.09, 0.74, "Registered\nBusiness User", scale=1.05, col="#312E81")
    _stick_actor(ax, 0.09, 0.40, "Demo\nExplorer", scale=1.05, col="#6D28D9")
    _stick_actor(ax, 0.09, 0.14, "Platform\nAdmin", scale=1.00, col="#0284C7")
    _stick_actor(ax, 0.91, 0.46, "LLM / Storage\nService", scale=1.05, col="#059669")

    ucs = [
        ("uc_auth", 0.34, 0.835, 0.24, 0.09, "Register / Login (JWT)", "#EEF2FF", "#4338CA"),
        ("uc_upload", 0.34, 0.705, 0.25, 0.09, "Upload & Clean CSV/XLSX", "#EEF2FF", "#4338CA"),
        ("uc_kpi", 0.34, 0.565, 0.25, 0.09, "Explore Dashboard KPIs", "#EFF6FF", "#1D4ED8"),
        ("uc_demo", 0.34, 0.385, 0.24, 0.09, "Launch 1-Click Demo", "#F5F3FF", "#6D28D9"),
        ("uc_admin", 0.34, 0.14, 0.24, 0.09, "Manage Tenant Users", "#F1F5F9", "#475569"),

        ("uc_roles", 0.67, 0.775, 0.235, 0.09, "Override Column Roles", "#F0FDF4", "#059669"),
        ("uc_ml", 0.67, 0.605, 0.24, 0.10, "Run ML (Forecast /\nRFM / Anomalies)", "#ECFEFF", "#0284C7"),
        ("uc_chat", 0.67, 0.415, 0.235, 0.09, "Query Ask InsightAI", "#ECFDF5", "#059669"),
        ("uc_pdf", 0.67, 0.215, 0.235, 0.09, "Export Executive PDF", "#FFF7ED", "#C2410C"),
    ]
    pos = {}
    for key, cx, cy, w, h, lbl, fc, ec in ucs:
        el = Ellipse((cx, cy), w, h, fc=fc, ec=ec, lw=2.0)
        ax.add_patch(el)
        ax.text(cx, cy, lbl, ha="center", va="center", fontsize=11.0, fontweight="bold", color="#0F172A", linespacing=1.18)
        pos[key] = (cx, cy, w, h)

    for k in ["uc_auth", "uc_upload", "uc_kpi"]:
        cx, cy, w, _ = pos[k]
        ax.plot([0.135, cx - w / 2], [0.74, cy], color="#334155", lw=1.6)

    for k in ["uc_kpi", "uc_demo"]:
        cx, cy, w, _ = pos[k]
        ax.plot([0.135, cx - w / 2], [0.40, cy], color="#6D28D9", lw=1.6)

    cx_a, cy_a, w_a, _ = pos["uc_admin"]
    ax.plot([0.135, cx_a - w_a / 2], [0.14, cy_a], color="#0284C7", lw=1.6)

    for k in ["uc_roles", "uc_ml", "uc_chat", "uc_pdf"]:
        cx, cy, w, _ = pos[k]
        ax.plot([cx + w / 2, 0.875], [cy, 0.46], color="#059669", lw=1.5)

    _arrow(ax, 0.465, 0.71, 0.555, 0.77, "<<extend>>", color="#059669", fs=10.0, ls="--", lw=1.5, ly_off=0.0)
    _arrow(ax, 0.465, 0.57, 0.55, 0.61, "<<include>>", color="#0284C7", fs=10.0, ls="--", lw=1.5, ly_off=0.015)
    _arrow(ax, 0.46, 0.54, 0.56, 0.42, "<<extend>>", color="#059669", fs=10.0, ls="--", lw=1.5, ly_off=-0.012)
    _arrow(ax, 0.67, 0.37, 0.67, 0.26, "<<extend>>", color="#C2410C", fs=10.0, ls="--", lw=1.5, lx_off=0.056, ly_off=0.0)
    _arrow(ax, 0.34, 0.43, 0.34, 0.52, "<<include>>", color="#6D28D9", fs=10.0, ls="--", lw=1.5, lx_off=-0.062, ly_off=0.0)

    ax.set_title("UML Use Case Diagram of InsightAI Platform", fontsize=14.8, fontweight="bold", color="#0F172A", pad=8)
    plt.tight_layout()
    fig.savefig(OUT / "fig2_usecase.png")
    plt.close(fig)


def make_fig3_architecture():
    fig, ax = plt.subplots(figsize=(9.2, 6.7), dpi=240)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    tiers = [
        (0.75, 0.22, "#F5F3FF", "#6D28D9", "TIER 1: PRESENTATION LAYER (React 18 + TypeScript SPA)"),
        (0.51, 0.21, "#EEF2FF", "#4338CA", "TIER 2: API GATEWAY, AUTH & SECURITY MIDDLEWARE"),
        (0.26, 0.22, "#ECFEFF", "#0284C7", "TIER 3: DOMAIN ANALYTICS, ML & REPORTING ENGINES"),
        (0.02, 0.21, "#ECFDF5", "#059669", "TIER 4: PERSISTENCE, OBJECT STORAGE & ASYNC QUEUES"),
    ]
    for y, h, fc, ec, title in tiers:
        _rbox(ax, 0.02, y, 0.96, h, "", fc=fc, ec=ec, lw=2.0, pad=0.008)
        ax.text(0.04, y + h - 0.032, title, ha="left", va="center", fontsize=11.4, fontweight="bold", color=ec)

    for t, x in [
        ("Landing & Auth UI\n(Obsidian / Light)", 0.04),
        ("React.lazy() Routes\nDashboard, ML, Chat", 0.355),
        ("Axios + Interceptors\n/health Warmup Ping", 0.67),
    ]:
        _rbox(ax, x, 0.77, 0.29, 0.135, t, fc="white", ec="#7C3AED", fs=11.0, pad=0.005)

    for t, x in [
        ("FastAPI 0.115 + ASGI\nCORS Whitelist", 0.04),
        ("Pydantic v2 Schemas\nOpenAPI 3.1 (/docs)", 0.355),
        ("Bcrypt + HS256 JWT\nMulti-Tenant RBAC", 0.67),
    ]:
        _rbox(ax, x, 0.53, 0.29, 0.125, t, fc="white", ec="#4F46E5", fs=11.0, pad=0.005)

    for t, x in [
        ("DataProcessor & Roles\nAnalyticsEngine KPIs", 0.04),
        ("ML: XGB / RF / LR / MA\nRFM & IsoForest", 0.355),
        ("Grounded Ask AI +\nReportLab PDF Export", 0.67),
    ]:
        _rbox(ax, x, 0.28, 0.29, 0.135, t, fc="white", ec="#0284C7", fs=10.8, pad=0.005)

    _cylinder(ax, 0.04, 0.038, 0.28, 0.13, "PostgreSQL 16 (SSL)\nSQLite Fallback", fc="white", ec="#059669", fs=10.8)
    _cylinder(ax, 0.36, 0.038, 0.28, 0.13, "StorageService\nLocal Disk / AWS S3", fc="white", ec="#059669", fs=10.8)
    _rbox(ax, 0.67, 0.045, 0.29, 0.12, "Celery 5.4 + Redis 7\nAsync Jobs & Cache", fc="white", ec="#059669", fs=10.8, pad=0.005)

    for idx_c, cx in enumerate([0.18, 0.50, 0.815]):
        lbl_1 = "HTTPS / JWT" if idx_c == 1 else ""
        lbl_2 = "DI / Service" if idx_c == 1 else ""
        lbl_3 = "SQL / I/O" if idx_c == 1 else ""
        _arrow(ax, cx, 0.77, cx, 0.71, lbl_1, fs=10.8, lx_off=0.075, ly_off=-0.008)
        _arrow(ax, cx, 0.53, cx, 0.47, lbl_2, fs=10.8, lx_off=0.075, ly_off=-0.008)
        _arrow(ax, cx, 0.28, cx, 0.22, lbl_3, fs=10.8, lx_off=0.068, ly_off=-0.008)

    ax.set_title("Four-Tier Technical Architecture of InsightAI", fontsize=14.8, fontweight="bold", color="#0F172A", pad=8)
    plt.tight_layout()
    fig.savefig(OUT / "fig3_architecture.png")
    plt.close(fig)


def make_fig3b_frontend_arch():
    fig, ax = plt.subplots(figsize=(9.6, 6.2), dpi=240)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    _rbox(ax, 0.03, 0.74, 0.94, 0.18,
          "React 18 + Vite 6 SPA Shell | React.lazy() + Suspense\n"
          "AuthGuard | Responsive Sidebar | DatasetSelector | Theme Toggle",
          fc="#F5F3FF", ec="#6D28D9", fs=11.4, lw=2.0)

    _rbox(ax, 0.03, 0.42, 0.29, 0.24,
          "<<context>> Providers\n---------------------\n"
          "- AuthContext (JWT)\n- DatasetContext (ID)\n- Theme & Toast UI",
          fc="#EEF2FF", ec="#4338CA", fs=11.0, lw=1.8)
    _rbox(ax, 0.355, 0.42, 0.29, 0.24,
          "<<pages>> Lazy Views\n---------------------\n"
          "Landing, Auth, KPI,\nUpload, Forecast, RFM,\nAnomalies, Chat, PDF",
          fc="#EFF6FF", ec="#1D4ED8", fs=11.0, lw=1.8)
    _rbox(ax, 0.68, 0.42, 0.29, 0.24,
          "<<ui>> Charts & Warmup\n---------------------\n"
          "- Recharts Visuals\n- 6 Executive KPIs\n- useBackendWarmup",
          fc="#ECFEFF", ec="#0284C7", fs=11.0, lw=1.8)

    _rbox(ax, 0.08, 0.08, 0.84, 0.23,
          "<<client>> Centralized Axios REST Adapter (src/api/client.ts)\n"
          "Bearer JWT Interceptor | 401 Auto-Logout | FastAPI Backend + Cold-Start Retry",
          fc="#ECFDF5", ec="#059669", fs=11.4, lw=2.0)

    _arrow(ax, 0.175, 0.74, 0.175, 0.66, "", lw=1.7)
    _arrow(ax, 0.50, 0.74, 0.50, 0.66, "", lw=1.7)
    _arrow(ax, 0.825, 0.74, 0.825, 0.66, "", lw=1.7)
    _arrow(ax, 0.175, 0.42, 0.175, 0.31, "State Sync", fs=10.8)
    _arrow(ax, 0.50, 0.42, 0.50, 0.31, "API Dispatch", fs=10.8)
    _arrow(ax, 0.825, 0.42, 0.825, 0.31, "/health Ping", fs=10.8)

    ax.set_title("Frontend Modular SPA & State-Management Architecture", fontsize=14.8, fontweight="bold", color="#0F172A", pad=8)
    plt.tight_layout()
    fig.savefig(OUT / "fig3b_frontend_arch.png")
    plt.close(fig)


def _draw_sequence(title, actors, messages, opt_alt_boxes, out_path):
    fig, ax = plt.subplots(figsize=(9.2, 6.8), dpi=240)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    for idx, (name, x, is_actor) in enumerate(actors):
        if is_actor:
            _stick_actor(ax, x, 0.90, name, scale=0.80, col="#312E81")
            top_line_y = 0.775
        else:
            _rbox(ax, x - 0.083, 0.845, 0.166, 0.095, name, fc="#EEF2FF", ec="#3730A3", fs=10.8, lw=1.9, pad=0.005)
            top_line_y = 0.84
        ax.plot([x, x], [0.04, top_line_y], linestyle="--", color="#64748B", lw=1.5, zorder=1)
        act_y0 = 0.075
        act_h = top_line_y - 0.03 - act_y0
        act = Rectangle((x - 0.012, act_y0), 0.024, act_h, fc="#DDD6FE", ec="#4338CA", lw=1.3, zorder=2)
        ax.add_patch(act)

    for tag, x0, y0, w, h, cond_lbl in opt_alt_boxes:
        frag = Rectangle((x0, y0), w, h, fc="none", ec="#0284C7", lw=1.6, linestyle="-.", zorder=2)
        ax.add_patch(frag)
        pent = Polygon([[x0, y0 + h], [x0 + 0.068, y0 + h], [x0 + 0.068, y0 + h - 0.032],
                        [x0 + 0.054, y0 + h - 0.044], [x0, y0 + h - 0.044]], fc="#0284C7", ec="#0284C7")
        ax.add_patch(pent)
        ax.text(x0 + 0.030, y0 + h - 0.022, tag, ha="center", va="center", fontsize=10.5, fontweight="bold", color="white", zorder=3)
        ax.text(x0 + 0.082, y0 + h - 0.023, cond_lbl, ha="left", va="center", fontsize=10.5, fontweight="bold", color="#0369A1", zorder=3)

    for y, x1, x2, label, is_ret, col, lx, ly in messages:
        ls = "--" if is_ret else "-"
        if abs(x1 - x2) < 0.01:
            ax.plot([x1, x1 + 0.052, x1 + 0.052], [y, y, y - 0.032], color=col, lw=1.7)
            _arrow(ax, x1 + 0.052, y - 0.032, x1 + 0.013, y - 0.032, "", color=col, ls="-")
            ax.text(x1 + 0.062, y - 0.014, label, ha="left", va="center", fontsize=10.4, fontweight="bold", color="#0F172A",
                    bbox=dict(boxstyle="round,pad=0.14", fc="white", ec="#CBD5E1", lw=0.6))
        else:
            sx1 = x1 + (0.013 if x2 > x1 else -0.013)
            sx2 = x2 - (0.013 if x2 > x1 else -0.013)
            _arrow(ax, sx1, y, sx2, y, label, color=col, fs=10.4, ls=ls, lw=1.7, lx_off=lx, ly_off=ly)

    ax.set_title(title, fontsize=14.6, fontweight="bold", color="#0F172A", pad=8)
    plt.tight_layout()
    fig.savefig(out_path)
    plt.close(fig)


def make_fig4_sequence():
    actors = [
        ("Business\nUser", 0.075, True),
        (":React SPA", 0.275, False),
        (":FastAPI\nRouter", 0.49, False),
        (":DataProcessor /\nML Pipeline", 0.69, False),
        (":PostgreSQL &\nStorage", 0.90, False),
    ]
    frags = [
        ("opt", 0.21, 0.39, 0.73, 0.20, "[auto-clean & infer 9 column roles]"),
        ("alt", 0.21, 0.07, 0.73, 0.24, "[trigger predictive ML suite]"),
    ]
    msgs = [
        (0.755, 0.075, 0.275, "1: Drop CSV/XLSX", False, "#4338CA", 0.025, 0.022),
        (0.695, 0.275, 0.49, "2: POST /datasets/upload (JWT)", False, "#4338CA", 0.0, 0.019),
        (0.630, 0.49, 0.69, "3: validate_and_clean(bytes)", False, "#0284C7", 0.0, 0.019),
        (0.515, 0.69, 0.69, "4: dedupe & map roles", False, "#0284C7", 0.0, 0.0),
        (0.425, 0.69, 0.90, "5: save CSV + Columns", False, "#059669", 0.0, 0.019),
        (0.345, 0.49, 0.275, "6: HTTP 201 (Quality %)", True, "#059669", 0.0, 0.018),
        (0.220, 0.275, 0.49, "7: POST /forecast & /rfm", False, "#6D28D9", 0.0, 0.019),
        (0.155, 0.49, 0.69, "8: fit XGB / KMeans / IsoForest", False, "#6D28D9", 0.0, 0.019),
        (0.095, 0.69, 0.275, "9: Return Forecasts & Alerts", True, "#059669", 0.0, 0.018),
    ]
    _draw_sequence("UML Sequence Diagram: Upload, Cleaning & ML Pipeline", actors, msgs, frags, OUT / "fig4_sequence.png")


def make_fig4b_sequence_chat_pdf():
    actors = [
        ("Business\nUser", 0.075, True),
        (":React Chat &\nReports UI", 0.275, False),
        (":FastAPI\nController", 0.49, False),
        (":Analytics /\nLLM Service", 0.71, False),
        (":ReportLab &\nFile Store", 0.915, False),
    ]
    frags = [
        ("alt", 0.43, 0.41, 0.34, 0.245, "[Pandas ground truth]"),
        ("opt", 0.22, 0.07, 0.74, 0.245, "[generate & stream PDF]"),
    ]
    msgs = [
        (0.755, 0.075, 0.275, "1: Ask business query", False, "#6D28D9", 0.025, 0.022),
        (0.695, 0.275, 0.49, "2: POST /api/chat/{id} + JWT", False, "#4338CA", 0.0, 0.019),
        (0.580, 0.49, 0.71, "3: compute_grounded_context()", False, "#0284C7", 0.0, 0.019),
        (0.515, 0.69, 0.69, "4: verify scalars & charts", False, "#0284C7", 0.0, 0.0),
        (0.445, 0.71, 0.275, "5: Grounded answer + Recharts", True, "#059669", 0.0, 0.018),
        (0.350, 0.075, 0.275, "6: Generate PDF Report", False, "#C2410C", 0.02, 0.019),
        (0.240, 0.275, 0.49, "7: POST /api/reports/{id}", False, "#4338CA", 0.0, 0.019),
        (0.170, 0.49, 0.915, "8: Render Charts + PDF file", False, "#C2410C", 0.0, 0.019),
        (0.100, 0.915, 0.275, "9: Stream binary PDF download", True, "#059669", 0.0, 0.018),
    ]
    _draw_sequence("UML Sequence Diagram: Grounded Chat & PDF Generation", actors, msgs, frags, OUT / "fig4b_sequence_chat_pdf.png")
