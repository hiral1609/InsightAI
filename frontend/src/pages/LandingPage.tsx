import React, { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import {
  Activity, ArrowRight, BarChart3, Check, ChevronDown, DollarSign,
  FileSpreadsheet, FileText, Layers, ShieldCheck, Sparkles, TrendingUp, Users, Zap,
} from "lucide-react";
import { useAuth } from "../context/AuthContext";
import { useDatasets } from "../hooks/useDataset";
import { useBackendWarmup } from "../hooks/useBackendWarmup";

const FAQS = [
  {
    q: "What file formats does InsightAI support?",
    a: "Upload CSV, XLS, and XLSX files up to 50MB. InsightAI automatically detects column types, parses formatted currencies, removes duplicate rows, and maps revenue, date, customer, product, and profit columns.",
  },
  {
    q: "Does InsightAI work without an external LLM API key?",
    a: "Yes. All KPI calculations, ML forecasting, K-Means segmentation, and anomaly detection run locally in Python. Without an LLM API key, our grounded rule-based engine generates executive summaries and Ask InsightAI responses directly from verified numbers.",
  },
  {
    q: "How accurate are the sales forecasts?",
    a: "InsightAI evaluates Moving Average, Linear Regression, Random Forest, and XGBoost against a temporal validation split, reporting MAE, RMSE, and MAPE with prediction intervals.",
  },
  {
    q: "Is my uploaded business data isolated and secure?",
    a: "Yes. Authentication uses bcrypt password hashing and signed JWT tokens. Every dataset, analytics query, and PDF report is strictly scoped to the authenticated owner.",
  },
];

export default function LandingPage() {
  useBackendWarmup();
  const { user } = useAuth();
  const { loadDemoDataset } = useDatasets();
  const navigate = useNavigate();
  const [openFaq, setOpenFaq] = useState<number | null>(0);
  const [demoBusy, setDemoBusy] = useState(false);

  const handleExploreDemo = async () => {
    if (user) {
      setDemoBusy(true);
      try {
        await loadDemoDataset();
        navigate("/dashboard");
      } finally {
        setDemoBusy(false);
      }
    } else {
      navigate("/register?demo=1");
    }
  };

  return (
    <div className="min-h-screen bg-[#060312] text-slate-100 relative overflow-x-hidden">
      {/* Subtle Violet Grid */}
      <div className="pointer-events-none fixed inset-0 bg-grid-pattern opacity-40" />

      {/* Top Navigation with Centered Translucent Pill Bar */}
      <header className="sticky top-0 z-40 border-b border-purple-500/15 bg-[#060312]/75 backdrop-blur-xl">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between">
          <Link to="/" className="flex items-center gap-2.5 font-bold text-lg tracking-tight text-white">
            <div className="w-8 h-8 rounded-xl btn-glow flex items-center justify-center">
              <BarChart3 className="w-4 h-4 text-white" />
            </div>
            <span>InsightAI</span>
          </Link>

          <nav className="hidden md:flex items-center gap-6 rounded-full border border-purple-400/20 bg-purple-950/30 px-6 py-2 text-xs font-medium text-purple-100/90 backdrop-blur-md">
            <a href="#features" className="hover:text-purple-300 transition-colors">Features</a>
            <a href="#how-it-works" className="hover:text-purple-300 transition-colors">How It Works</a>
            <a href="#technology" className="hover:text-purple-300 transition-colors">Technology</a>
            <a href="#pricing" className="hover:text-purple-300 transition-colors">Pricing</a>
            <a href="#faq" className="hover:text-purple-300 transition-colors">FAQ</a>
          </nav>

          <div className="flex items-center gap-3">
            {user ? (
              <Link to="/dashboard" className="inline-flex items-center gap-1.5 rounded-full btn-glow text-white px-5 py-2 text-xs sm:text-sm font-semibold">
                Open Dashboard <ArrowRight className="w-4 h-4" />
              </Link>
            ) : (
              <>
                <Link to="/login" className="hidden sm:inline-flex items-center gap-1.5 px-3.5 py-2 text-sm font-medium text-purple-100 hover:text-purple-300 transition-colors">
                  Sign In
                </Link>
                <Link to="/register" className="inline-flex items-center gap-1.5 rounded-full btn-glow text-white px-5 py-2 text-sm font-semibold">
                  Get Started
                </Link>
              </>
            )}
          </div>
        </div>
      </header>

      {/* Hero Section with Seamless Blended Right-Side Photo + Rich Royal Purple Glows */}
      <section className="relative overflow-hidden min-h-[600px] lg:min-h-[660px] flex items-center">
        {/* Deep Neon Royal Purple + Violet Ambient Orbs */}
        <div className="pointer-events-none absolute -top-36 -left-20 w-[560px] h-[560px] rounded-full bg-purple-700/35 blur-[150px] animate-pulse-glow" />
        <div className="pointer-events-none absolute top-1/3 left-1/3 w-[420px] h-[420px] rounded-full bg-fuchsia-700/20 blur-[145px]" />
        <div className="pointer-events-none absolute top-6 right-10 w-[580px] h-[580px] rounded-full bg-violet-600/40 blur-[135px] animate-pulse-glow" />

        {/* Seamlessly Blended Right-Side Background Photo */}
        <div
          className="pointer-events-none absolute inset-y-0 right-0 w-full lg:w-[64%] overflow-hidden"
          style={{
            WebkitMaskImage: "radial-gradient(ellipse 84% 86% at 68% 48%, #000 40%, transparent 95%)",
            maskImage: "radial-gradient(ellipse 84% 86% at 68% 48%, #000 40%, transparent 95%)",
          }}
        >
          <img
            src="/images/hero-analytics.jpg"
            alt=""
            className="w-full h-full object-cover object-center opacity-80 lg:opacity-90 scale-105 hue-rotate-[28deg] saturate-125"
          />
          <div className="absolute inset-0 bg-gradient-to-r from-[#060312] via-[#060312]/70 lg:via-[#060312]/40 to-transparent" />
          <div className="absolute inset-0 bg-gradient-to-t from-[#060312] via-transparent to-[#060312]/80" />
          <div className="absolute inset-0 bg-gradient-to-tr from-purple-700/40 via-violet-600/25 to-indigo-500/15 mix-blend-color" />
        </div>

        {/* Glowing Purple-to-Lavender Animated SVG Line Chart & Floating Badges */}
        <div className="pointer-events-none hidden md:block absolute inset-y-0 right-0 w-[56%] z-10 overflow-hidden">
          <svg
            viewBox="0 0 600 360"
            className="absolute right-4 bottom-12 w-[90%] h-auto opacity-90 drop-shadow-[0_0_20px_rgba(168,85,247,0.85)]"
            fill="none"
          >
            <defs>
              <linearGradient id="heroLineGrad" x1="0" y1="0" x2="1" y2="0">
                <stop offset="0%" stopColor="#7C3AED" stopOpacity="0.2" />
                <stop offset="50%" stopColor="#A855F7" stopOpacity="0.95" />
                <stop offset="100%" stopColor="#E879F9" stopOpacity="1" />
              </linearGradient>
              <linearGradient id="heroAreaUnder" x1="0" y1="0" x2="0" y2="1">
                <stop offset="0%" stopColor="#9333EA" stopOpacity="0.34" />
                <stop offset="100%" stopColor="#060312" stopOpacity="0" />
              </linearGradient>
            </defs>
            <path
              d="M20 310 L110 275 L165 290 L235 215 L295 232 L365 148 L430 165 L515 70 L575 35 L575 350 L20 350 Z"
              fill="url(#heroAreaUnder)"
            />
            <path
              d="M20 310 L110 275 L165 290 L235 215 L295 232 L365 148 L430 165 L515 70 L575 35"
              stroke="url(#heroLineGrad)"
              strokeWidth="3.2"
              strokeLinecap="round"
              strokeLinejoin="round"
            />
            <circle cx="235" cy="215" r="5" fill="#C084FC" />
            <circle cx="365" cy="148" r="5" fill="#D8B4FE" />
            <circle cx="515" cy="70" r="6" fill="#F0ABFC" />
            <circle cx="515" cy="70" r="15" stroke="#A855F7" strokeOpacity="0.6" strokeWidth="2" className="animate-ping" />
          </svg>

          {/* Floating Neon Purple Currency Circle */}
          <div className="absolute top-16 left-[18%] rounded-full w-12 h-12 btn-glow flex items-center justify-center text-white animate-float-slow">
            <DollarSign className="w-6 h-6" />
          </div>

          {/* Floating Growth Metric Chip */}
          <div className="absolute top-20 right-10 rounded-xl glass-panel px-3.5 py-2 flex items-center gap-2.5 shadow-[0_0_24px_-4px_rgba(168,85,247,0.55)] animate-float-delayed">
            <TrendingUp className="w-4 h-4 text-purple-300" />
            <div>
              <p className="text-[10px] uppercase tracking-wider text-purple-200/80">Forecast Lift</p>
              <p className="text-xs font-bold text-white tabular-nums">+18.4% MoM</p>
            </div>
          </div>

          {/* Floating Donut Ring */}
          <div className="absolute bottom-14 right-12 w-16 h-16 animate-float-slow drop-shadow-[0_0_22px_rgba(168,85,247,0.65)]">
            <svg viewBox="0 0 64 64" className="w-full h-full">
              <circle cx="32" cy="32" r="22" fill="none" stroke="rgba(192,132,252,0.28)" strokeWidth="9" />
              <circle
                cx="32"
                cy="32"
                r="22"
                fill="none"
                stroke="#F3E8FF"
                strokeWidth="9"
                strokeDasharray="88 50"
                strokeLinecap="round"
                transform="rotate(-90 32 32)"
              />
            </svg>
          </div>
        </div>

        {/* Left Foreground Copy & CTAs */}
        <div className="relative z-20 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 w-full py-16 lg:py-24">
          <div className="max-w-xl space-y-6">
            <div className="inline-flex items-center gap-2 rounded-full border border-purple-400/40 bg-purple-600/20 backdrop-blur-md px-3.5 py-1 text-xs font-semibold text-purple-200 shadow-[0_0_20px_-4px_rgba(168,85,247,0.5)]">
              <Zap className="w-3.5 h-3.5 text-purple-300" />
              AI-Powered Business Intelligence Platform
            </div>

            <h1 className="text-4xl sm:text-5xl lg:text-[54px] font-extrabold tracking-tight text-white leading-[1.08]">
              Turn Your Business Data Into{" "}
              <span className="bg-gradient-to-r from-purple-300 via-fuchsia-300 to-violet-400 bg-clip-text text-transparent">
                Intelligent Decisions
              </span>
            </h1>

            <p className="text-base sm:text-lg text-purple-100/75 leading-relaxed">
              Upload any sales CSV or Excel spreadsheet to automatically clean dirty records, monitor live KPIs,
              forecast revenue with XGBoost, segment customers via K-Means, detect anomalies, and chat with Ask InsightAI.
            </p>

            <div className="flex flex-wrap items-center gap-3.5 pt-1">
              <Link
                to={user ? "/upload" : "/register"}
                className="inline-flex items-center gap-2 rounded-full btn-glow text-white px-7 py-3.5 text-sm font-semibold"
              >
                Get Started <ArrowRight className="w-4 h-4" />
              </Link>
              <button
                onClick={handleExploreDemo}
                disabled={demoBusy}
                className="inline-flex items-center gap-2 rounded-full border border-purple-400/35 bg-purple-950/40 hover:bg-purple-800/40 backdrop-blur-md text-white px-6 py-3.5 text-sm font-semibold transition-all"
              >
                <Sparkles className="w-4 h-4 text-purple-300" />
                {demoBusy ? "Loading Demo..." : "Explore Demo"}
              </button>
            </div>

            <div className="flex flex-wrap items-center gap-x-6 gap-y-2 pt-3 text-xs font-medium text-purple-100/80">
              <span className="flex items-center gap-1.5"><Check className="w-4 h-4 text-purple-400" /> Automated Data Cleaning</span>
              <span className="flex items-center gap-1.5"><Check className="w-4 h-4 text-purple-400" /> XGBoost & RFM ML</span>
              <span className="flex items-center gap-1.5"><Check className="w-4 h-4 text-purple-400" /> Executive PDF Reports</span>
            </div>
          </div>
        </div>
      </section>

      {/* Powered By Tech Stack Strip */}
      <div className="relative z-10 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 pb-12 pt-4 text-center">
        <p className="text-xs font-medium uppercase tracking-widest text-purple-200/50 mb-5">
          Engineered with Modern Data & Machine Learning Infrastructure
        </p>
        <div className="flex flex-wrap items-center justify-center gap-x-10 gap-y-4 text-sm font-semibold text-purple-100/70">
          <span>FastAPI</span>
          <span>PostgreSQL</span>
          <span>XGBoost</span>
          <span>Scikit-Learn</span>
          <span>Pandas & NumPy</span>
          <span>Celery + Redis</span>
        </div>
      </div>

      {/* Rich Royal-Purple Technology Showcase Banner */}
      <section id="technology" className="relative z-10 py-8">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="relative rounded-3xl overflow-hidden border border-purple-400/40 bg-gradient-to-r from-[#3B0764] via-[#6D28D9] to-[#4F46E5] shadow-[0_24px_60px_-15px_rgba(124,58,237,0.55)] min-h-[340px] flex items-center">
            <div
              className="pointer-events-none hidden lg:block absolute inset-y-0 left-0 w-[55%]"
              style={{
                WebkitMaskImage: "linear-gradient(to right, #000 45%, transparent 98%)",
                maskImage: "linear-gradient(to right, #000 45%, transparent 98%)",
              }}
            >
              <img
                src="/images/tech-banner.jpg"
                alt="AI Business Intelligence Analytics Technology"
                className="w-full h-full object-cover object-center opacity-85 hue-rotate-[22deg]"
              />
            </div>

            <div className="relative z-10 w-full grid grid-cols-1 lg:grid-cols-12 items-center">
              <div className="hidden lg:block lg:col-span-6" />
              <div className="lg:col-span-6 p-8 sm:p-12 space-y-5">
                <p className="text-xs font-bold uppercase tracking-widest text-purple-200">
                  Built for Modern Analysts
                </p>
                <h2 className="text-3xl sm:text-4xl font-extrabold tracking-tight text-white leading-tight">
                  Technology Built For Serious Business Decisions.
                </h2>
                <p className="text-sm sm:text-base text-purple-100 leading-relaxed">
                  InsightAI combines automated schema detection, deterministic statistical calculations, K-Means RFM
                  clustering, and Isolation Forest anomaly detection?so every insight is backed by verifiable numbers.
                </p>
                <div className="pt-2">
                  <button
                    onClick={handleExploreDemo}
                    className="inline-flex items-center gap-2 rounded-full bg-[#060312] hover:bg-[#120728] border border-purple-300/35 text-white px-6 py-3 text-sm font-semibold shadow-lg transition-all"
                  >
                    Launch Interactive Demo <ArrowRight className="w-4 h-4 text-purple-300" />
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Features */}
      <section id="features" className="relative z-10 py-20">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="max-w-2xl mb-12">
            <p className="text-xs font-semibold uppercase tracking-wider text-purple-400">Platform Capabilities</p>
            <h2 className="text-3xl font-bold tracking-tight text-white mt-1">
              Everything required for end-to-end decision intelligence
            </h2>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {[
              { icon: FileSpreadsheet, title: "Smart CSV & Excel Ingestion", desc: "Drag-and-drop ingestion with currency parsing, duplicate removal, missing value handling, and intelligent column role detection." },
              { icon: Layers, title: "Dynamic KPI Dashboards", desc: "Interactive revenue, profit, order, product, region, and customer growth visualizations computed directly from your dataset." },
              { icon: TrendingUp, title: "Multi-Model Sales Forecasting", desc: "Compare Moving Average, Linear Regression, Random Forest, and XGBoost predictions across 7, 30, and 90-day horizons." },
              { icon: Users, title: "RFM Customer Segmentation", desc: "Automatic K-Means clustering across Recency, Frequency, and Monetary value to uncover VIP, Loyal, and At-Risk cohorts." },
              { icon: Activity, title: "Isolation Forest Anomaly Detection", desc: "Automatically surface unexpected revenue drops, order spikes, and behavioral shifts with severity scoring and explanations." },
              { icon: FileText, title: "Grounded AI Insights & PDF Reports", desc: "Ask InsightAI natural-language questions backed by safe analytics queries, and export executive PDFs with embedded charts." },
            ].map((f) => {
              const Icon = f.icon;
              return (
                <div key={f.title} className="rounded-2xl glass-panel glass-card-hover p-6">
                  <div className="w-11 h-11 rounded-xl bg-purple-600/25 border border-purple-400/35 text-purple-300 flex items-center justify-center mb-4 shadow-[0_0_18px_-4px_rgba(168,85,247,0.45)]">
                    <Icon className="w-5 h-5" />
                  </div>
                  <h3 className="text-base font-semibold text-white mb-2">{f.title}</h3>
                  <p className="text-sm text-purple-100/75 leading-relaxed">{f.desc}</p>
                </div>
              );
            })}
          </div>
        </div>
      </section>

      {/* How It Works */}
      <section id="how-it-works" className="relative z-10 py-20 border-y border-purple-500/15 bg-purple-950/15">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center max-w-2xl mx-auto mb-14">
            <p className="text-xs font-semibold uppercase tracking-wider text-purple-400">How It Works</p>
            <h2 className="text-3xl font-bold tracking-tight text-white mt-1">
              From raw spreadsheet to executive action in 3 steps
            </h2>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            {[
              { step: "01", title: "Upload & Auto-Clean", desc: "Upload CSV, XLS, or XLSX files. InsightAI validates schema, cleans dirty records, and maps business columns automatically." },
              { step: "02", title: "Analyze & Predict", desc: "Our Python analytics and ML pipeline runs KPI aggregations, XGBoost forecasting, K-Means RFM clustering, and Isolation Forest checks." },
              { step: "03", title: "Ask & Export", desc: "Query Ask InsightAI in plain English and download executive PDF reports ready for leadership reviews." },
            ].map((item) => (
              <div key={item.step} className="rounded-2xl glass-panel glass-card-hover p-6">
                <span className="text-3xl font-extrabold bg-gradient-to-r from-purple-300 via-fuchsia-300 to-violet-400 bg-clip-text text-transparent select-none">
                  {item.step}
                </span>
                <h3 className="text-lg font-semibold text-white mt-2 mb-2">{item.title}</h3>
                <p className="text-sm text-purple-100/75">{item.desc}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Pricing */}
      <section id="pricing" className="relative z-10 py-20">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center max-w-2xl mx-auto mb-12">
            <p className="text-xs font-semibold uppercase tracking-wider text-purple-400">Pricing</p>
            <h2 className="text-3xl font-bold tracking-tight text-white mt-1">Simple plans built for growing teams</h2>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6 max-w-5xl mx-auto">
            {[
              { name: "Starter", price: "$0", desc: "Ideal for students, analysts, and portfolio exploration.", features: ["Up to 10 datasets", "Auto cleaning & KPIs", "Rule-based AI insights", "PDF report exports"], featured: false },
              { name: "Growth", price: "$49", desc: "For scaling commerce and SaaS teams.", features: ["Unlimited datasets", "XGBoost & RF forecasting", "K-Means RFM segmentation", "Configurable LLM insights"], featured: true },
              { name: "Enterprise", price: "Custom", desc: "Dedicated VPC, AWS S3, and RBAC governance.", features: ["AWS S3 & EC2 deployment", "Celery distributed workers", "Role-based access control", "Custom LLM endpoints"], featured: false },
            ].map((tier) => (
              <div
                key={tier.name}
                className={`rounded-2xl p-7 glass-card-hover ${
                  tier.featured
                    ? "border border-purple-400/60 bg-gradient-to-b from-purple-700/35 via-violet-900/35 to-[#090418]/95 shadow-[0_0_38px_-6px_rgba(168,85,247,0.55)]"
                    : "glass-panel"
                }`}
              >
                <h3 className="text-lg font-bold text-white">{tier.name}</h3>
                <div className="mt-3 flex items-baseline gap-1">
                  <span className="text-3xl font-extrabold text-white">{tier.price}</span>
                  {tier.price !== "Custom" && <span className="text-xs text-purple-200/60">/month</span>}
                </div>
                <p className="text-sm text-purple-100/75 mt-2 mb-6">{tier.desc}</p>
                <ul className="space-y-2.5 text-sm mb-7">
                  {tier.features.map((feat) => (
                    <li key={feat} className="flex items-center gap-2 text-purple-50">
                      <Check className="w-4 h-4 text-purple-300 shrink-0" /> {feat}
                    </li>
                  ))}
                </ul>
                <Link
                  to="/register"
                  className={`block text-center rounded-full py-2.5 text-sm font-semibold transition-all ${
                    tier.featured ? "btn-glow text-white" : "border border-purple-400/25 bg-purple-950/40 hover:bg-purple-800/40 text-white"
                  }`}
                >
                  Get Started
                </Link>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* FAQ */}
      <section id="faq" className="relative z-10 py-20 border-t border-purple-500/15 bg-purple-950/15">
        <div className="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8">
          <h2 className="text-3xl font-bold tracking-tight text-center text-white mb-10">Frequently Asked Questions</h2>
          <div className="space-y-3">
            {FAQS.map((item, idx) => (
              <div key={item.q} className="rounded-2xl glass-panel overflow-hidden">
                <button
                  onClick={() => setOpenFaq(openFaq === idx ? null : idx)}
                  className="w-full px-5 py-4 flex items-center justify-between text-left text-sm font-semibold text-white"
                >
                  <span>{item.q}</span>
                  <ChevronDown className={`w-4 h-4 text-purple-300 transition-transform ${openFaq === idx ? "rotate-180" : ""}`} />
                </button>
                {openFaq === idx && <div className="px-5 pb-4 text-sm text-purple-100/75 leading-relaxed">{item.a}</div>}
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="relative z-10 border-t border-purple-500/15 py-10">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex flex-col sm:flex-row items-center justify-between gap-4 text-sm text-purple-200/60">
          <div className="flex items-center gap-2 font-semibold text-white">
            <ShieldCheck className="w-4 h-4 text-purple-400" />
            <span>InsightAI ? AI-Powered Business Intelligence Platform</span>
          </div>
          <p>? {new Date().getFullYear()} InsightAI. Built with FastAPI, React, Scikit-Learn & XGBoost.</p>
        </div>
      </footer>
    </div>
  );
}
