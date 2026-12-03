from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse, FancyBboxPatch, Polygon, Rectangle
import matplotlib.lines as mlines

OUT = Path(__file__).resolve().parent / "report_assets"
OUT.mkdir(parents=True, exist_ok=True)


def _rbox(ax, x, y, w, h, text="", fc="#EEF2FF", ec="#3730A3", tc="#0F172A", fs=10, bold=True, lw=1.8, pad=0.015):
    p = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad={pad},rounding_size=0.025", fc=fc, ec=ec, lw=lw)
    ax.add_patch(p)
    if text:
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs,
                fontweight="bold" if bold else "normal", color=tc)


def _arrow(ax, x1, y1, x2, y2, label="", color="#1E293B", fs=9.6, ls="-", lw=1.6, ly_off=0.018, lx_off=0.0):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, linestyle=ls, shrinkA=1, shrinkB=1))
    if label:
        mx, my = (x1 + x2) / 2 + lx_off, (y1 + y2) / 2 + ly_off
        ax.text(mx, my, label, ha="center", va="bottom", fontsize=fs, fontweight="bold", color="#0F172A",
                bbox=dict(boxstyle="round,pad=0.14", fc="white", ec="#CBD5E1", lw=0.6, alpha=0.95))


def _line(ax, x1, y1, x2, y2, label="", color="#334155", fs=9.6, ls="-", lw=1.5):
    ax.plot([x1, x2], [y1, y2], color=color, lw=lw, linestyle=ls)
    if label:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2 + 0.018
        ax.text(mx, my, label, ha="center", va="bottom", fontsize=fs, color="#1E293B",
                bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.9))


def _stick_actor(ax, cx, cy, label, scale=1.0, col="#312E81"):
    # Head
    head = Circle((cx, cy + 0.055 * scale), 0.022 * scale, fc="#EEF2FF", ec=col, lw=1.8)
    ax.add_patch(head)
    # Torso
    ax.plot([cx, cx], [cy + 0.033 * scale, cy - 0.020 * scale], color=col, lw=1.8)
    # Arms
    ax.plot([cx - 0.030 * scale, cx + 0.030 * scale], [cy + 0.015 * scale, cy + 0.015 * scale], color=col, lw=1.8)
    # Legs
    ax.plot([cx, cx - 0.025 * scale], [cy - 0.020 * scale, cy - 0.062 * scale], color=col, lw=1.8)
    ax.plot([cx, cx + 0.025 * scale], [cy - 0.020 * scale, cy - 0.062 * scale], color=col, lw=1.8)
    ax.text(cx, cy - 0.088 * scale, label, ha="center", va="top", fontsize=10.8, fontweight="bold", color=col)


def _cylinder(ax, x, y, w, h, text, fc="#ECFEFF", ec="#0284C7", fs=9.5):
    eh = h * 0.22
    body = Rectangle((x, y + eh / 2), w, h - eh, fc=fc, ec="none")
    ax.add_patch(body)
    ax.plot([x, x], [y + eh / 2, y + h - eh / 2], color=ec, lw=1.8)
    ax.plot([x + w, x + w], [y + eh / 2, y + h - eh / 2], color=ec, lw=1.8)
    bot = Ellipse((x + w / 2, y + eh / 2), w, eh, fc=fc, ec=ec, lw=1.8)
    top = Ellipse((x + w / 2, y + h - eh / 2), w, eh, fc="#E0F2FE", ec=ec, lw=1.8)
    ax.add_patch(bot)
    ax.add_patch(top)
    ax.text(x + w / 2, y + h * 0.44, text, ha="center", va="center", fontsize=fs, fontweight="bold", color="#0F172A")


def make_fig1_block():
    fig, ax = plt.subplots(figsize=(11.2, 5.8), dpi=240)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    # Stage 1 -> Stage 5 Signal Block Diagram with distinct sub-blocks & feedback path
    _rbox(ax, 0.03, 0.56, 0.16, 0.30, "", fc="#F5F3FF", ec="#6D28D9", lw=2.0)
    ax.text(0.11, 0.82, "1. INGESTION", ha="center", va="center", fontsize=10, fontweight="bold", color="#4C1D95")
    _rbox(ax, 0.045, 0.70, 0.13, 0.08, "CSV / XLS / XLSX\n(<= 50 MB)", fc="white", ec="#7C3AED", fs=9.6, lw=1.2, pad=0.005)
    _rbox(ax, 0.045, 0.585, 0.13, 0.08, "JWT Auth & Size\nGuard", fc="white", ec="#7C3AED", fs=9.6, lw=1.2, pad=0.005)

    _rbox(ax, 0.23, 0.56, 0.18, 0.30, "", fc="#EEF2FF", ec="#4338CA", lw=2.0)
    ax.text(0.32, 0.82, "2. DATA HYGIENE", ha="center", va="center", fontsize=10, fontweight="bold", color="#312E81")
    _rbox(ax, 0.245, 0.70, 0.15, 0.08, "Deduplicate, Currency\n& Date Parser", fc="white", ec="#4F46E5", fs=9.6, lw=1.2, pad=0.005)
    _rbox(ax, 0.245, 0.585, 0.15, 0.08, "9-Role Heuristic &\nQuality Score", fc="white", ec="#4F46E5", fs=9.6, lw=1.2, pad=0.005)

    _rbox(ax, 0.45, 0.56, 0.17, 0.30, "", fc="#EFF6FF", ec="#1D4ED8", lw=2.0)
    ax.text(0.535, 0.82, "3. ANALYTICS", ha="center", va="center", fontsize=10, fontweight="bold", color="#1E3A8A")
    _rbox(ax, 0.465, 0.70, 0.14, 0.08, "6 Executive KPIs\n& Growth Deltas", fc="white", ec="#2563EB", fs=9.6, lw=1.2, pad=0.005)
    _rbox(ax, 0.465, 0.585, 0.14, 0.08, "Date / Category /\nRegion Slicing", fc="white", ec="#2563EB", fs=9.6, lw=1.2, pad=0.005)

    _rbox(ax, 0.66, 0.56, 0.16, 0.30, "", fc="#ECFEFF", ec="#0284C7", lw=2.0)
    ax.text(0.74, 0.82, "4. ML ENGINE", ha="center", va="center", fontsize=10, fontweight="bold", color="#0C4A6E")
    _rbox(ax, 0.675, 0.70, 0.13, 0.08, "XGB / RF / LR / MA\nForecasts (90% CI)", fc="white", ec="#0284C7", fs=8.3, lw=1.2, pad=0.005)
    _rbox(ax, 0.675, 0.585, 0.13, 0.08, "K-Means RFM &\nIsolation Forest", fc="white", ec="#0284C7", fs=8.3, lw=1.2, pad=0.005)

    _rbox(ax, 0.86, 0.56, 0.12, 0.30, "", fc="#ECFDF5", ec="#059669", lw=2.0)
    ax.text(0.92, 0.82, "5. OUTPUTS", ha="center", va="center", fontsize=10, fontweight="bold", color="#065F46")
    _rbox(ax, 0.872, 0.70, 0.096, 0.08, "Recharts UI &\nAsk InsightAI", fc="white", ec="#059669", fs=8.2, lw=1.2, pad=0.005)
    _rbox(ax, 0.872, 0.585, 0.096, 0.08, "ReportLab\nPDF Export", fc="white", ec="#059669", fs=8.2, lw=1.2, pad=0.005)

    # Bottom shared infrastructure (right under Analytics/ML) & clean non-crossing feedback loop
    _cylinder(ax, 0.44, 0.13, 0.24, 0.22, "PostgreSQL 16 +\nFile Store (Local/S3)", fc="#F8FAFC", ec="#475569", fs=10.2)
    _rbox(ax, 0.14, 0.15, 0.24, 0.18, "Manual Column Override\nController (PATCH /reanalyze)", fc="#FEF3C7", ec="#D97706", tc="#78350F", fs=10.0)

    _arrow(ax, 0.19, 0.71, 0.23, 0.71, "Raw", fs=9.6)
    _arrow(ax, 0.41, 0.71, 0.45, 0.71, "Clean DF", fs=9.6)
    _arrow(ax, 0.62, 0.71, 0.66, 0.71, "Series", fs=9.6)
    _arrow(ax, 0.82, 0.71, 0.86, 0.71, "JSON", fs=9.6)

    # Clean orthogonal DB arrows (zero crossings!)
    ax.plot([0.36, 0.36, 0.46], [0.56, 0.44, 0.44], color="#1E293B", lw=1.6)
    _arrow(ax, 0.46, 0.44, 0.46, 0.35, "Persist", fs=9.6, lx_off=-0.04, ly_off=-0.01)
    _arrow(ax, 0.56, 0.56, 0.56, 0.35, "Cache", fs=9.6, lx_off=0.04, ly_off=-0.01)
    # Feedback loop along outer bottom from Outputs -> Override Controller -> Data Hygiene
    ax.plot([0.92, 0.92, 0.26], [0.56, 0.06, 0.06], color="#D97706", lw=1.8)
    _arrow(ax, 0.26, 0.06, 0.26, 0.15, "", color="#D97706", lw=1.8)
    _arrow(ax, 0.28, 0.33, 0.28, 0.56, "Role Override", color="#D97706", fs=9.6, lx_off=-0.055, ly_off=-0.02)

    ax.set_title("End-to-End System Flow Block Diagram of InsightAI", fontsize=13.5, fontweight="bold", color="#0F172A", pad=8)
    plt.tight_layout()
    fig.savefig(OUT / "fig1_block_diagram.png")
    plt.close(fig)


def make_fig2_usecase():
    # AUTHENTIC UML USE CASE DIAGRAM: Stick Figures + Boundary Box + Ellipses + <<include>>/<<extend>>
    fig, ax = plt.subplots(figsize=(10.2, 6.5), dpi=240)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    # System Boundary Rectangle
    bnd = Rectangle((0.20, 0.05), 0.60, 0.90, fc="#F8FAFC", ec="#1E1B4B", lw=2.2)
    ax.add_patch(bnd)
    ax.text(0.50, 0.925, "<<system>> InsightAI BI Platform", ha="center", va="center", fontsize=12, fontweight="bold", color="#1E1B4B")

    # Stick-Figure Actors OUTSIDE boundary
    _stick_actor(ax, 0.09, 0.74, "Registered\nBusiness User", scale=1.15, col="#312E81")
    _stick_actor(ax, 0.09, 0.36, "Demo\nExplorer", scale=1.05, col="#6D28D9")
    _stick_actor(ax, 0.09, 0.14, "Platform\nAdmin", scale=1.00, col="#0284C7")
    _stick_actor(ax, 0.91, 0.42, "LLM / Storage\nService", scale=1.05, col="#059669")

    # Generalization hollow triangle arrows from Demo Explorer / Admin -> User? Or direct associations cleanly
    # Non-crossing two-lane Use Case Ellipses! Left actors connect cleanly to primary ellipses; secondary ellipses connect cleanly via <<include>>/<<extend>>
    ucs = [
        ("uc_auth", 0.34, 0.84, 0.22, 0.085, "Register / Login (JWT)", "#EEF2FF", "#4338CA"),
        ("uc_upload", 0.34, 0.71, 0.23, 0.085, "Upload & Clean CSV/XLSX", "#EEF2FF", "#4338CA"),
        ("uc_kpi", 0.34, 0.57, 0.23, 0.085, "Explore Dashboard KPIs", "#EFF6FF", "#1D4ED8"),
        ("uc_demo", 0.34, 0.42, 0.22, 0.085, "Launch 1-Click Demo", "#F5F3FF", "#6D28D9"),
        ("uc_admin", 0.34, 0.15, 0.22, 0.085, "Manage Tenant Users", "#F1F5F9", "#475569"),

        ("uc_roles", 0.68, 0.78, 0.22, 0.085, "Override Column Roles", "#F0FDF4", "#059669"),
        ("uc_ml", 0.68, 0.61, 0.23, 0.095, "Run ML (Forecast /\nRFM / Anomalies)", "#ECFEFF", "#0284C7"),
        ("uc_chat", 0.68, 0.42, 0.22, 0.085, "Query Ask InsightAI", "#ECFDF5", "#059669"),
        ("uc_pdf", 0.68, 0.23, 0.22, 0.085, "Export Executive PDF", "#FFF7ED", "#C2410C"),
    ]
    pos = {}
    for key, cx, cy, w, h, lbl, fc, ec in ucs:
        el = Ellipse((cx, cy), w, h, fc=fc, ec=ec, lw=1.8)
        ax.add_patch(el)
        ax.text(cx, cy, lbl, ha="center", va="center", fontsize=10.4, fontweight="bold", color="#0F172A")
        pos[key] = (cx, cy, w, h)

    # Clean non-crossing Actor -> Primary Use Case links
    for k in ["uc_auth", "uc_upload", "uc_kpi"]:
        cx, cy, w, _ = pos[k]
        ax.plot([0.135, cx - w / 2], [0.74, cy], color="#334155", lw=1.4)

    for k in ["uc_kpi", "uc_demo"]:
        cx, cy, w, _ = pos[k]
        ax.plot([0.135, cx - w / 2], [0.36, cy], color="#6D28D9", lw=1.4)

    cx_a, cy_a, w_a, _ = pos["uc_admin"]
    ax.plot([0.135, cx_a - w_a / 2], [0.14, cy_a], color="#0284C7", lw=1.4)

    # Right External Service Actor cleanly touches right-hand ellipses ONLY (no crossing!)
    for k in ["uc_roles", "uc_ml", "uc_chat", "uc_pdf"]:
        cx, cy, w, _ = pos[k]
        ax.plot([cx + w / 2, 0.875], [cy, 0.42], color="#059669", lw=1.3)

    # Clean UML <<include>> / <<extend>> dependencies between left & right lanes
    _arrow(ax, 0.455, 0.71, 0.57, 0.78, "<<extend>>", color="#059669", fs=9.2, ls="--", lw=1.4, ly_off=0.004)
    _arrow(ax, 0.455, 0.57, 0.565, 0.61, "<<include>>", color="#0284C7", fs=9.2, ls="--", lw=1.4, ly_off=0.014)
    _arrow(ax, 0.45, 0.54, 0.575, 0.43, "<<extend>>", color="#059669", fs=9.2, ls="--", lw=1.4, ly_off=-0.012)
    _arrow(ax, 0.68, 0.375, 0.68, 0.275, "<<extend>>", color="#C2410C", fs=9.2, ls="--", lw=1.4, lx_off=0.052, ly_off=0.0)
    _arrow(ax, 0.34, 0.465, 0.34, 0.525, "<<include>>", color="#6D28D9", fs=9.2, ls="--", lw=1.3, lx_off=-0.058, ly_off=0.0)

    ax.set_title("UML Use Case Diagram of InsightAI Platform", fontsize=13.5, fontweight="bold", color="#0F172A", pad=8)
    plt.tight_layout()
    fig.savefig(OUT / "fig2_usecase.png")
    plt.close(fig)


def make_fig3_architecture():
    fig, ax = plt.subplots(figsize=(10.2, 6.3), dpi=240)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    tiers = [
        (0.75, 0.21, "#F5F3FF", "#6D28D9", "TIER 1: PRESENTATION LAYER (React 18 + TypeScript SPA)"),
        (0.51, 0.20, "#EEF2FF", "#4338CA", "TIER 2: API GATEWAY, AUTH & SECURITY MIDDLEWARE"),
        (0.26, 0.21, "#ECFEFF", "#0284C7", "TIER 3: DOMAIN ANALYTICS, ML & REPORTING ENGINES"),
        (0.03, 0.19, "#ECFDF5", "#059669", "TIER 4: PERSISTENCE, OBJECT STORAGE & ASYNC QUEUES"),
    ]
    for y, h, fc, ec, title in tiers:
        _rbox(ax, 0.03, y, 0.94, h, "", fc=fc, ec=ec, lw=1.8, pad=0.008)
        ax.text(0.05, y + h - 0.032, title, ha="left", va="center", fontsize=10, fontweight="bold", color=ec)

    # Tier 1 components
    for i, (t, x) in enumerate([
        ("Landing & Auth UI\n(Obsidian / Light Toggle)", 0.05),
        ("React.lazy() Routes\nDashboard, ML, Chat, PDF", 0.36),
        ("Axios Client + Interceptors\n/health Warmup Ping", 0.67),
    ]):
        _rbox(ax, x, 0.775, 0.28, 0.125, t, fc="white", ec="#7C3AED", fs=10.2, pad=0.006)

    # Tier 2 components
    for t, x in [
        ("FastAPI 0.115 + Uvicorn ASGI\nCORS Origin Whitelist", 0.05),
        ("Pydantic v2 Validation\nOpenAPI 3.1 (/docs)", 0.36),
        ("Passlib Bcrypt + HS256 JWT\nMulti-Tenant RBAC Guards", 0.67),
    ]:
        _rbox(ax, x, 0.535, 0.28, 0.12, t, fc="white", ec="#4F46E5", fs=10.2, pad=0.006)

    # Tier 3 components
    for t, x in [
        ("DataProcessor & Role Mapper\nAnalyticsEngine KPIs", 0.05),
        ("ML Suite: XGB / RF / LR / MA\nK-Means RFM + Isolation Forest", 0.36),
        ("Grounded Ask InsightAI +\nReportLab / Matplotlib PDF", 0.67),
    ]:
        _rbox(ax, x, 0.285, 0.28, 0.125, t, fc="white", ec="#0284C7", fs=10.0, pad=0.006)

    # Tier 4 cylinders & workers
    _cylinder(ax, 0.06, 0.045, 0.26, 0.125, "PostgreSQL 16 (SSL)\nSQLite Fallback (Dev)", fc="white", ec="#059669", fs=10.0)
    _cylinder(ax, 0.37, 0.045, 0.26, 0.125, "StorageService\nLocal Disk / AWS S3", fc="white", ec="#059669", fs=10.0)
    _rbox(ax, 0.67, 0.05, 0.28, 0.115, "Celery 5.4 + Redis 7\nAsync Workers & Cache", fc="white", ec="#059669", fs=10.0, pad=0.006)

    for idx_c, cx in enumerate([0.19, 0.50, 0.81]):
        lbl_1 = "HTTPS / JWT" if idx_c == 1 else ""
        lbl_2 = "DI / Service" if idx_c == 1 else ""
        lbl_3 = "SQL / I/O" if idx_c == 1 else ""
        _arrow(ax, cx, 0.77, cx, 0.71, lbl_1, fs=10.2, lx_off=0.065, ly_off=-0.015)
        _arrow(ax, cx, 0.53, cx, 0.47, lbl_2, fs=10.2, lx_off=0.065, ly_off=-0.015)
        _arrow(ax, cx, 0.28, cx, 0.22, lbl_3, fs=10.2, lx_off=0.060, ly_off=-0.015)

    ax.set_title("Four-Tier Technical Architecture of InsightAI", fontsize=13.5, fontweight="bold", color="#0F172A", pad=8)
    plt.tight_layout()
    fig.savefig(OUT / "fig3_architecture.png")
    plt.close(fig)


def make_fig3b_frontend_arch():
    fig, ax = plt.subplots(figsize=(11.2, 5.8), dpi=240)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    _rbox(ax, 0.04, 0.74, 0.92, 0.18,
          "React 18 + Vite 6 SPA Shell  |  BrowserRouter + React.lazy() + Suspense\n"
          "AuthGuard  |  Responsive Sidebar  |  DatasetSelector  |  Theme Toggle",
          fc="#F5F3FF", ec="#6D28D9", fs=10.5, lw=2.0)

    _rbox(ax, 0.04, 0.43, 0.28, 0.23,
          "<<context>> Global Providers\n------------------------\n"
          "- AuthContext (JWT Token)\n- DatasetContext (Active ID)\n- Theme & Toast Contexts",
          fc="#EEF2FF", ec="#4338CA", fs=10.2, lw=1.7)
    _rbox(ax, 0.36, 0.43, 0.28, 0.23,
          "<<pages>> Lazy Feature Views\n------------------------\n"
          "Landing, Auth, Dashboard,\nUpload, Forecast, RFM,\nAnomalies, Chat, Reports",
          fc="#EFF6FF", ec="#1D4ED8", fs=10.2, lw=1.7)
    _rbox(ax, 0.68, 0.43, 0.28, 0.23,
          "<<ui>> Charts & Warmup Hooks\n------------------------\n"
          "- Recharts Area / Bar / Scatter\n- 6 Executive KPI Cards\n- useBackendWarmup (/health)",
          fc="#ECFEFF", ec="#0284C7", fs=10.2, lw=1.7)

    _rbox(ax, 0.10, 0.09, 0.80, 0.23,
          "<<client>> Centralized Axios REST Adapter (src/api/client.ts)\n"
          "Bearer JWT Request Interceptor  |  401 Auto-Logout Guard  |  extractErrorMessage()\n"
          "REST Targets:  /api/auth/*   /api/datasets/*   /api/analytics/*   /api/forecast/*   /api/chat/*   /api/reports/*",
          fc="#ECFDF5", ec="#059669", fs=9.5, lw=1.8)

    _arrow(ax, 0.18, 0.74, 0.18, 0.66)
    _arrow(ax, 0.50, 0.74, 0.50, 0.66)
    _arrow(ax, 0.82, 0.74, 0.82, 0.66)
    _arrow(ax, 0.50, 0.43, 0.50, 0.32, "Typed Promises", fs=8.8)
    _arrow(ax, 0.22, 0.43, 0.28, 0.32, "Inject JWT", fs=8.8)

    ax.set_title("Frontend React Component, Context & API Client Architecture", fontsize=13.5, fontweight="bold", color="#0F172A", pad=8)
    plt.tight_layout()
    fig.savefig(OUT / "fig3b_frontend_arch.png")
    plt.close(fig)


def _draw_sequence(title, actors, messages, opt_alt_boxes, out_path):
    # Authentic UML Sequence Diagram: Actor stick figure + Participant rectangles + Lifelines + Activation bars + Alt boxes!
    fig, ax = plt.subplots(figsize=(10.4, 6.6), dpi=240)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    for idx, (name, x, is_actor) in enumerate(actors):
        if is_actor:
            _stick_actor(ax, x, 0.88, name, scale=0.82, col="#312E81")
            top_line_y = 0.79
        else:
            _rbox(ax, x - 0.082, 0.84, 0.164, 0.085, name, fc="#EEF2FF", ec="#3730A3", fs=10.2, lw=1.7, pad=0.005)
            top_line_y = 0.84
        ax.plot([x, x], [0.06, top_line_y], linestyle="--", color="#64748B", lw=1.4, zorder=1)
        # Activation bar spanning active workflow slice
        act_y0 = 0.12 + (idx % 2) * 0.04
        act_h = top_line_y - 0.04 - act_y0
        act = Rectangle((x - 0.011, act_y0), 0.022, act_h, fc="#DDD6FE", ec="#4338CA", lw=1.2, zorder=2)
        ax.add_patch(act)

    # Combined fragment boxes (UML alt / opt)
    for tag, x0, y0, w, h, cond_lbl in opt_alt_boxes:
        frag = Rectangle((x0, y0), w, h, fc="none", ec="#0284C7", lw=1.4, linestyle="-.", zorder=2)
        ax.add_patch(frag)
        pent = Polygon([[x0, y0 + h], [x0 + 0.065, y0 + h], [x0 + 0.065, y0 + h - 0.028],
                        [x0 + 0.052, y0 + h - 0.04], [x0, y0 + h - 0.04]], fc="#0284C7", ec="#0284C7")
        ax.add_patch(pent)
        ax.text(x0 + 0.028, y0 + h - 0.020, tag, ha="center", va="center", fontsize=9.8, fontweight="bold", color="white", zorder=3)
        ax.text(x0 + 0.08, y0 + h - 0.022, cond_lbl, ha="left", va="center", fontsize=9.8, fontweight="bold", color="#0369A1", zorder=3)

    # Messages (solid synchronous -> vs dashed return <--)
    for y, x1, x2, label, is_ret, col in messages:
        ls = "--" if is_ret else "-"
        if abs(x1 - x2) < 0.01:
            # Self-call UML loop arrow on same lifeline
            ax.plot([x1, x1 + 0.055, x1 + 0.055], [y, y, y - 0.032], color=col, lw=1.5)
            _arrow(ax, x1 + 0.055, y - 0.032, x1 + 0.012, y - 0.032, "", color=col, ls="-")
            ax.text(x1 + 0.062, y - 0.014, label, ha="left", va="center", fontsize=9.8, fontweight="bold", color="#0F172A",
                    bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="#CBD5E1", lw=0.5))
        else:
            sx1 = x1 + (0.012 if x2 > x1 else -0.012)
            sx2 = x2 - (0.012 if x2 > x1 else -0.012)
            _arrow(ax, sx1, y, sx2, y, label, color=col, fs=9.6, ls=ls, lw=1.6, ly_off=0.012)

    ax.set_title(title, fontsize=13.5, fontweight="bold", color="#0F172A", pad=8)
    plt.tight_layout()
    fig.savefig(out_path)
    plt.close(fig)


def make_fig4_sequence():
    actors = [
        ("Business\nUser", 0.08, True),
        (":React SPA", 0.28, False),
        (":FastAPI Router", 0.49, False),
        (":DataProcessor /\nML Pipeline", 0.71, False),
        (":PostgreSQL &\nStorage", 0.91, False),
    ]
    frags = [
        ("opt", 0.22, 0.40, 0.73, 0.16, "[auto-clean & infer 9 roles]"),
        ("alt", 0.22, 0.11, 0.73, 0.25, "[trigger predictive ML suite]"),
    ]
    msgs = [
        (0.75, 0.08, 0.28, "1: Drop CSV/XLSX File", False, "#4338CA"),
        (0.68, 0.28, 0.49, "2: POST /api/datasets/upload (JWT)", False, "#4338CA"),
        (0.61, 0.49, 0.71, "3: validate_and_clean(bytes)", False, "#0284C7"),
        (0.51, 0.71, 0.71, "4: dedupe, impute & map roles", False, "#0284C7"),
        (0.43, 0.71, 0.91, "5: save CSV + DatasetColumn", False, "#059669"),
        (0.32, 0.49, 0.28, "6: HTTP 201 (Quality Score %)", True, "#059669"),
        (0.24, 0.28, 0.49, "7: POST /forecast & /segmentation", False, "#6D28D9"),
        (0.16, 0.49, 0.71, "8: fit XGBoost / KMeans / IsoForest", False, "#6D28D9"),
        (0.09, 0.71, 0.28, "9: Return Forecasts, RFM & Alerts", True, "#059669"),
    ]
    _draw_sequence("UML Sequence Diagram: Dataset Upload, Cleaning & ML Pipeline", actors, msgs, frags, OUT / "fig4_sequence.png")


def make_fig4b_sequence_chat_pdf():
    actors = [
        ("Business\nUser", 0.08, True),
        (":React Chat &\nReports UI", 0.28, False),
        (":FastAPI\nController", 0.49, False),
        (":AnalyticsEngine /\nLLM Service", 0.71, False),
        (":ReportLab &\nFile Store", 0.91, False),
    ]
    frags = [
        ("alt", 0.43, 0.42, 0.34, 0.245, "[Pandas ground truth]"),
        ("opt", 0.23, 0.08, 0.73, 0.245, "[generate & stream PDF]"),
    ]
    msgs = [
        (0.76, 0.08, 0.28, "1: Ask business question", False, "#6D28D9"),
        (0.70, 0.28, 0.49, "2: POST /api/chat/{id} + JWT", False, "#4338CA"),
        (0.585, 0.49, 0.71, "3: compute_grounded_context()", False, "#0284C7"),
        (0.52, 0.71, 0.71, "4: verify scalars & chart data", False, "#0284C7"),
        (0.45, 0.71, 0.28, "5: Grounded answer + Recharts JSON", True, "#059669"),
        (0.355, 0.08, 0.28, "6: Click Generate PDF Report", False, "#C2410C"),
        (0.245, 0.28, 0.49, "7: POST /api/reports/{id}", False, "#4338CA"),
        (0.175, 0.49, 0.91, "8: Render Matplotlib + PDF file", False, "#C2410C"),
        (0.105, 0.91, 0.28, "9: Stream binary PDF download", True, "#059669"),
    ]
    _draw_sequence("UML Sequence Diagram: Grounded Ask InsightAI & Executive PDF Generation", actors, msgs, frags, OUT / "fig4b_sequence_chat_pdf.png")
