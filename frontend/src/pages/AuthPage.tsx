import React, { useEffect, useState } from "react";
import { Link, useNavigate, useSearchParams } from "react-router-dom";
import {
  ArrowLeft, ArrowRight, BarChart3, Building2, CheckCircle2, Eye, EyeOff,
  Lock, Mail, ShieldCheck, Sparkles, TrendingUp, User as UserIcon,
} from "lucide-react";
import { useAuth } from "../context/AuthContext";
import { useToast } from "../context/ToastContext";
import { useDatasets } from "../hooks/useDataset";
import { useBackendWarmup } from "../hooks/useBackendWarmup";
import axios from "axios";
import { api, getErrorMessage } from "../services/api";

export default function AuthPage({ mode }: { mode: "login" | "register" | "forgot" }) {
  const { status: backendStatus } = useBackendWarmup();
  const { login, register } = useAuth();
  const { loadDemoDataset } = useDatasets();
  const { addToast } = useToast();
  const navigate = useNavigate();
  const [searchParams] = useSearchParams();

  const [name, setName] = useState("");
  const [company, setCompany] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [showPassword, setShowPassword] = useState(false);
  const [submitting, setSubmitting] = useState(false);
  const [wakingServer, setWakingServer] = useState(false);
  const [forgotSent, setForgotSent] = useState(false);
  const [authError, setAuthError] = useState<string | null>(null);

  useEffect(() => {
    setName("");
    setCompany("");
    setEmail("");
    setPassword("");
    setShowPassword(false);
    setForgotSent(false);
    setAuthError(null);
    if (mode === "login" || mode === "register") {
      localStorage.removeItem("insightai_token");
      localStorage.removeItem("insightai_active_dataset_id");
    }
  }, [mode]);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setSubmitting(true);
    setWakingServer(false);
    setAuthError(null);
    const wakeTimer = setTimeout(() => setWakingServer(true), 3000);
    try {
      if (mode === "login") {
        await login(email, password);
        addToast("Welcome back to InsightAI!", "success");
        navigate("/dashboard");
      } else if (mode === "register") {
        await register(name, email, password, company || undefined);
        addToast("Account created successfully!", "success");
        if (searchParams.get("demo") === "1") {
          await loadDemoDataset();
        }
        navigate("/dashboard");
      } else {
        await api.post("/auth/forgot-password", { email });
        setForgotSent(true);
        addToast("Password reset instructions sent if the account exists.", "info");
      }
    } catch (err) {
      const msg = getErrorMessage(err);
      setAuthError(msg);
      addToast(msg, "error");
    } finally {
      clearTimeout(wakeTimer);
      setWakingServer(false);
      setSubmitting(false);
    }
  };

  const handleInstantDemoSignIn = async () => {
    setSubmitting(true);
    setWakingServer(false);
    setAuthError(null);
    const wakeTimer = setTimeout(() => setWakingServer(true), 3000);
    try {
      try {
        await login("demo_chrome@insightai.dev", "Password123");
      } catch (loginErr) {
        if (axios.isAxiosError(loginErr) && loginErr.response?.status === 401) {
          await register("Demo Analyst", "demo_chrome@insightai.dev", "Password123", "InsightAI Demo Corp");
        } else {
          throw loginErr;
        }
      }
      await loadDemoDataset();
      addToast("Signed into Demo Workspace!", "success");
      navigate("/dashboard");
    } catch (err) {
      const msg = getErrorMessage(err);
      setAuthError(msg);
      addToast(msg, "error");
    } finally {
      clearTimeout(wakeTimer);
      setWakingServer(false);
      setSubmitting(false);
    }
  };

  return (
    <div className="min-h-screen bg-[#060312] text-slate-100 relative overflow-hidden flex">
      {/* Ambient Radial Glow Orbs */}
      <div className="pointer-events-none fixed inset-0 bg-grid-pattern opacity-40" />
      <div className="pointer-events-none fixed -top-40 -left-40 w-[520px] h-[520px] rounded-full bg-purple-600/30 blur-[130px] animate-pulse-glow" />
      <div className="pointer-events-none fixed -bottom-40 -right-32 w-[520px] h-[520px] rounded-full bg-violet-600/35 blur-[140px] animate-pulse-glow" />

      {/* Left Showcase Panel (Desktop) */}
      <div className="hidden lg:flex lg:w-1/2 relative z-10 flex-col justify-between p-12 border-r border-white/10">
        <div>
          <Link to="/" className="inline-flex items-center gap-2.5 font-bold text-xl tracking-tight text-white">
            <div className="w-9 h-9 rounded-xl btn-glow flex items-center justify-center">
              <BarChart3 className="w-5 h-5 text-white" />
            </div>
            <span>InsightAI</span>
          </Link>
        </div>

        <div className="max-w-lg space-y-7">
          <div className="inline-flex items-center gap-2 rounded-full border border-purple-400/35 bg-purple-600/20 px-3.5 py-1 text-xs font-semibold text-purple-300">
            <Sparkles className="w-3.5 h-3.5" /> Enterprise Decision Intelligence
          </div>

          <h2 className="text-4xl font-extrabold tracking-tight leading-[1.15] text-white">
            Your command center for{" "}
            <span className="bg-gradient-to-r from-purple-300 via-fuchsia-300 to-violet-400 bg-clip-text text-transparent">
              predictive revenue & AI insights.
            </span>
          </h2>

          <p className="text-sm text-slate-300 leading-relaxed">
            Upload raw CSV or Excel spreadsheets, automatically detect anomalies, run XGBoost sales forecasts,
            and ask questions in plain English—all inside an isolated, encrypted workspace.
          </p>

          {/* Floating Visual Telemetry Card */}
          <div className="relative rounded-2xl glass-panel p-5 shadow-elevated overflow-hidden">
            <div className="flex items-center justify-between mb-4">
              <div>
                <p className="text-[11px] uppercase tracking-wider text-purple-300 font-semibold">Live Demo Snapshot</p>
                <p className="text-base font-bold text-white mt-0.5">Q4 Revenue Trajectory</p>
              </div>
              <span className="inline-flex items-center gap-1 rounded-full bg-emerald-500/15 border border-emerald-400/30 px-2.5 py-1 text-xs font-semibold text-emerald-300">
                <TrendingUp className="w-3.5 h-3.5" /> +18.4%
              </span>
            </div>

            <div className="grid grid-cols-3 gap-3 mb-4">
              <div className="rounded-xl bg-white/[0.04] border border-white/10 p-3">
                <p className="text-[11px] text-slate-400">Revenue</p>
                <p className="text-base font-bold tabular-nums text-white mt-0.5">$2.35M</p>
              </div>
              <div className="rounded-xl bg-white/[0.04] border border-white/10 p-3">
                <p className="text-[11px] text-slate-400">Profit Margin</p>
                <p className="text-base font-bold tabular-nums text-purple-300 mt-0.5">52.1%</p>
              </div>
              <div className="rounded-xl bg-white/[0.04] border border-white/10 p-3">
                <p className="text-[11px] text-slate-400">RFM Segments</p>
                <p className="text-base font-bold tabular-nums text-indigo-300 mt-0.5">5 Tiers</p>
              </div>
            </div>

            <div className="flex items-end gap-2 h-16 pt-2">
              {[38, 46, 42, 58, 64, 72, 68, 84, 92, 100].map((h, i) => (
                <div
                  key={i}
                  className="flex-1 rounded-t-md bg-gradient-to-t from-blue-600/80 to-cyan-400/90 transition-all"
                  style={{ height: `${h}%` }}
                />
              ))}
            </div>
          </div>

          <div className="flex flex-wrap gap-5 text-xs text-slate-300">
            <span className="flex items-center gap-1.5"><CheckCircle2 className="w-4 h-4 text-purple-400" /> JWT + Bcrypt Auth</span>
            <span className="flex items-center gap-1.5"><CheckCircle2 className="w-4 h-4 text-purple-400" /> Zero-Hallucination Grounding</span>
            <span className="flex items-center gap-1.5"><CheckCircle2 className="w-4 h-4 text-purple-400" /> Instant PDF Exports</span>
          </div>
        </div>

        <div className="flex items-center gap-2 text-xs text-slate-400">
          <ShieldCheck className="w-4 h-4 text-purple-400" />
          <span>End-to-end workspace isolation for every business dataset.</span>
        </div>
      </div>

      {/* Right Auth Form Panel */}
      <div className="w-full lg:w-1/2 relative z-10 flex flex-col justify-center px-5 py-10 sm:px-10">
        <div className="mx-auto w-full max-w-md">
          <div className="flex items-center justify-between mb-6">
            <Link to="/" className="inline-flex items-center gap-1.5 text-xs font-medium text-slate-400 hover:text-purple-300 transition-colors">
              <ArrowLeft className="w-3.5 h-3.5" /> Back to Home
            </Link>
            <div className="lg:hidden flex items-center gap-2 font-bold text-white">
              <div className="w-7 h-7 rounded-lg btn-glow flex items-center justify-center">
                <BarChart3 className="w-4 h-4" />
              </div>
              <span>InsightAI</span>
            </div>
          </div>

          {/* Auth Mode Switcher Pills */}
          {mode !== "forgot" && (
            <div className="grid grid-cols-2 rounded-xl bg-white/[0.04] border border-white/10 p-1 mb-6">
              <Link
                to="/login"
                className={`text-center py-2 rounded-lg text-xs font-semibold transition-all ${
                  mode === "login"
                    ? "bg-gradient-to-r from-purple-600 via-fuchsia-600 to-violet-600 text-white shadow-sm"
                    : "text-slate-400 hover:text-white"
                }`}
              >
                Sign In
              </Link>
              <Link
                to="/register"
                className={`text-center py-2 rounded-lg text-xs font-semibold transition-all ${
                  mode === "register"
                    ? "bg-gradient-to-r from-purple-600 via-fuchsia-600 to-violet-600 text-white shadow-sm"
                    : "text-slate-400 hover:text-white"
                }`}
              >
                Create Account
              </Link>
            </div>
          )}

          <div className="rounded-2xl glass-panel p-7 sm:p-8 shadow-elevated">
            <div className="mb-6">
              <h1 className="text-2xl font-bold text-white tracking-tight">
                {mode === "login" && "Welcome back"}
                {mode === "register" && "Create your account"}
                {mode === "forgot" && "Reset your password"}
              </h1>
              <p className="text-sm text-slate-400 mt-1">
                {mode === "login" && "Sign in to access your BI dashboards, forecasts & reports."}
                {mode === "register" && "Launch your AI-powered analytics workspace in seconds."}
                {mode === "forgot" && "Enter your email and we will send reset instructions."}
              </p>
            </div>

            {forgotSent ? (
              <div className="text-center space-y-4 py-4">
                <p className="text-sm text-slate-300">
                  If an account is registered for <strong className="text-white">{email}</strong>, password reset instructions have been dispatched.
                </p>
                <Link to="/login" className="inline-flex items-center gap-2 rounded-xl btn-glow text-white px-5 py-2.5 text-sm font-semibold">
                  Return to Sign In <ArrowRight className="w-4 h-4" />
                </Link>
              </div>
            ) : (
              <form onSubmit={handleSubmit} autoComplete="off" className="space-y-4">
                {mode === "register" && (
                  <>
                    <div>
                      <label className="block text-xs font-semibold text-slate-300 mb-1.5">Full Name</label>
                      <div className="relative">
                        <UserIcon className="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2" />
                        <input
                          type="text"
                          required
                          minLength={2}
                          name="insightai_full_name"
                          autoComplete="off"
                          value={name}
                          onChange={(e) => setName(e.target.value)}
                          placeholder="Alex Morgan"
                          className="w-full rounded-xl border border-white/10 bg-white/[0.05] text-white placeholder:text-slate-500 pl-10 pr-3.5 py-2.5 text-sm focus:outline-none focus:ring-2 focus:ring-cyan-400/60 focus:border-cyan-400/60"
                        />
                      </div>
                    </div>
                    <div>
                      <label className="block text-xs font-semibold text-slate-300 mb-1.5">Company (Optional)</label>
                      <div className="relative">
                        <Building2 className="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2" />
                        <input
                          type="text"
                          name="insightai_company"
                          autoComplete="off"
                          value={company}
                          onChange={(e) => setCompany(e.target.value)}
                          placeholder="Acme Analytics"
                          className="w-full rounded-xl border border-white/10 bg-white/[0.05] text-white placeholder:text-slate-500 pl-10 pr-3.5 py-2.5 text-sm focus:outline-none focus:ring-2 focus:ring-cyan-400/60 focus:border-cyan-400/60"
                        />
                      </div>
                    </div>
                  </>
                )}

                <div>
                  <label className="block text-xs font-semibold text-slate-300 mb-1.5">Email Address</label>
                  <div className="relative">
                    <Mail className="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2" />
                    <input
                      type="email"
                      required
                      name="insightai_email"
                      autoComplete="off"
                      value={email}
                      onChange={(e) => setEmail(e.target.value)}
                      placeholder="you@company.com"
                      className="w-full rounded-xl border border-white/10 bg-white/[0.05] text-white placeholder:text-slate-500 pl-10 pr-3.5 py-2.5 text-sm focus:outline-none focus:ring-2 focus:ring-cyan-400/60 focus:border-cyan-400/60"
                    />
                  </div>
                </div>

                {mode !== "forgot" && (
                  <div>
                    <div className="flex items-center justify-between mb-1.5">
                      <label className="block text-xs font-semibold text-slate-300">Password</label>
                      {mode === "login" && (
                        <Link to="/forgot-password" className="text-xs font-medium text-purple-400 hover:text-purple-300 hover:underline">
                          Forgot password?
                        </Link>
                      )}
                    </div>
                    <div className="relative">
                      <Lock className="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2" />
                      <input
                        type={showPassword ? "text" : "password"}
                        required
                        minLength={6}
                        name="insightai_password"
                        autoComplete="new-password"
                        value={password}
                        onChange={(e) => setPassword(e.target.value)}
                        placeholder="••••••••"
                        className="w-full rounded-xl border border-white/10 bg-white/[0.05] text-white placeholder:text-slate-500 pl-10 pr-10 py-2.5 text-sm focus:outline-none focus:ring-2 focus:ring-cyan-400/60 focus:border-cyan-400/60"
                      />
                      <button
                        type="button"
                        onClick={() => setShowPassword((prev) => !prev)}
                        className="absolute right-3 top-1/2 -translate-y-1/2 text-slate-400 hover:text-white"
                        aria-label={showPassword ? "Hide password" : "Show password"}
                      >
                        {showPassword ? <EyeOff className="w-4 h-4" /> : <Eye className="w-4 h-4" />}
                      </button>
                    </div>
                  </div>
                )}

                {authError && mode === "login" && (
                  <div className="rounded-xl px-3.5 py-2.5 text-xs border bg-rose-500/10 border-rose-400/30 text-rose-200 space-y-1.5">
                    <p className="font-semibold">{authError}</p>
                    <p className="text-slate-300 leading-relaxed">
                      Old accounts stored in Render&apos;s expired 30-day free database are no longer present on the fallback store.
                      Please{" "}
                      <Link to="/register" className="text-purple-300 font-semibold underline hover:text-white">
                        Create Account
                      </Link>{" "}
                      once to re-register your email, or use 1-Click Demo below.
                    </p>
                  </div>
                )}

                {backendStatus !== "ready" && (
                  <div className={`rounded-xl px-3 py-2 text-xs font-medium border flex items-center gap-2 ${
                    backendStatus === "offline"
                      ? "bg-rose-500/10 border-rose-400/30 text-rose-200"
                      : "bg-amber-500/10 border-amber-400/30 text-amber-200"
                  }`}>
                    <span className={`w-2 h-2 rounded-full shrink-0 ${
                      backendStatus === "offline" ? "bg-rose-400" : "bg-amber-400 animate-pulse"
                    }`} />
                    <span>
                      {backendStatus === "offline"
                        ? "Backend API server did not respond. Please ensure your Render/local backend is active."
                        : "Connecting & waking up backend server..."}
                    </span>
                  </div>
                )}

                <button
                  type="submit"
                  disabled={submitting}
                  className="w-full rounded-xl btn-glow text-white py-2.5 text-sm font-semibold flex items-center justify-center gap-2 disabled:opacity-50"
                >
                  <span>
                    {submitting
                      ? (wakingServer ? "Waking up server (~20s)..." : "Authenticating...")
                      : mode === "login"
                      ? "Sign In to Workspace"
                      : mode === "register"
                      ? "Create Account"
                      : "Send Reset Link"}
                  </span>
                  {!submitting && <ArrowRight className="w-4 h-4" />}
                </button>
              </form>
            )}

            {mode !== "forgot" && (
              <div className="mt-5 pt-5 border-t border-white/10 space-y-3">
                <button
                  type="button"
                  onClick={handleInstantDemoSignIn}
                  disabled={submitting}
                  className="w-full rounded-xl border border-purple-400/35 bg-purple-600/20 hover:bg-cyan-500/20 text-cyan-200 py-2.5 text-xs font-semibold flex items-center justify-center gap-2 transition-colors disabled:opacity-50"
                >
                  <Sparkles className="w-4 h-4 text-purple-400" />
                  1-Click Demo Workspace (No Setup Needed)
                </button>
                <p className="text-center text-xs text-slate-400">
                  {mode === "login" ? (
                    <>New to InsightAI? <Link to="/register" className="font-semibold text-purple-400 hover:underline">Create an account</Link></>
                  ) : (
                    <>Already registered? <Link to="/login" className="font-semibold text-purple-400 hover:underline">Sign in</Link></>
                  )}
                </p>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
