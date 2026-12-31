import React from "react";
import { AlertTriangle, ArrowRight, Database, Sparkles, UploadCloud } from "lucide-react";
import { Link } from "react-router-dom";

export function CardSkeleton({ className = "h-28" }: { className?: string }) {
  return (
    <div
      className={`animate-pulse rounded-2xl border border-slate-200/70 dark:border-slate-800 bg-white dark:bg-navy-800/60 p-5 ${className}`}
    >
      <div className="h-3 w-24 bg-slate-200 dark:bg-slate-700 rounded mb-3" />
      <div className="h-7 w-32 bg-slate-200 dark:bg-slate-700 rounded mb-2" />
      <div className="h-3 w-20 bg-slate-100 dark:bg-slate-800 rounded" />
    </div>
  );
}

export function DashboardSkeleton() {
  return (
    <div className="space-y-6">
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-6 gap-4">
        {Array.from({ length: 6 }).map((_, i) => (
          <CardSkeleton key={i} />
        ))}
      </div>
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <CardSkeleton className="h-80" />
        <CardSkeleton className="h-80" />
      </div>
    </div>
  );
}

export interface EmptyHighlight {
  title: string;
  detail: string;
}

const ACCENT_MAP: Record<string, {
  glow: string;
  badge: string;
  iconBox: string;
  chip: string;
  btn: string;
}> = {
  indigo: {
    glow: "from-indigo-500/15 via-violet-500/10 to-transparent border-indigo-500/25",
    badge: "bg-indigo-500/15 text-indigo-600 dark:text-indigo-300 border-indigo-400/30",
    iconBox: "bg-indigo-500/15 text-indigo-600 dark:text-indigo-300 border-indigo-400/30",
    chip: "bg-indigo-50 text-indigo-700 border-indigo-200 dark:bg-indigo-950/50 dark:text-indigo-200 dark:border-indigo-700/50",
    btn: "bg-indigo-600 hover:bg-indigo-700 shadow-indigo-500/25",
  },
  emerald: {
    glow: "from-emerald-500/15 via-teal-500/10 to-transparent border-emerald-500/25",
    badge: "bg-emerald-500/15 text-emerald-700 dark:text-emerald-300 border-emerald-400/30",
    iconBox: "bg-emerald-500/15 text-emerald-600 dark:text-emerald-300 border-emerald-400/30",
    chip: "bg-emerald-50 text-emerald-700 border-emerald-200 dark:bg-emerald-950/50 dark:text-emerald-200 dark:border-emerald-700/50",
    btn: "bg-emerald-600 hover:bg-emerald-700 shadow-emerald-500/25",
  },
  purple: {
    glow: "from-purple-500/15 via-fuchsia-500/10 to-transparent border-purple-500/25",
    badge: "bg-purple-500/15 text-purple-700 dark:text-purple-300 border-purple-400/30",
    iconBox: "bg-purple-500/15 text-purple-600 dark:text-purple-300 border-purple-400/30",
    chip: "bg-purple-50 text-purple-700 border-purple-200 dark:bg-purple-950/50 dark:text-purple-200 dark:border-purple-700/50",
    btn: "bg-purple-600 hover:bg-purple-700 shadow-purple-500/25",
  },
  amber: {
    glow: "from-amber-500/15 via-rose-500/10 to-transparent border-amber-500/25",
    badge: "bg-amber-500/15 text-amber-700 dark:text-amber-300 border-amber-400/30",
    iconBox: "bg-amber-500/15 text-amber-600 dark:text-amber-300 border-amber-400/30",
    chip: "bg-amber-50 text-amber-700 border-amber-200 dark:bg-amber-950/50 dark:text-amber-200 dark:border-amber-700/50",
    btn: "bg-amber-600 hover:bg-amber-700 shadow-amber-500/25",
  },
  cyan: {
    glow: "from-cyan-500/15 via-blue-500/10 to-transparent border-cyan-500/25",
    badge: "bg-cyan-500/15 text-cyan-700 dark:text-cyan-300 border-cyan-400/30",
    iconBox: "bg-cyan-500/15 text-cyan-600 dark:text-cyan-300 border-cyan-400/30",
    chip: "bg-cyan-50 text-cyan-700 border-cyan-200 dark:bg-cyan-950/50 dark:text-cyan-200 dark:border-cyan-700/50",
    btn: "bg-cyan-600 hover:bg-cyan-700 shadow-cyan-500/25",
  },
};

export function EmptyDatasetState({
  icon,
  badge,
  accent = "indigo",
  title = "No Dataset Selected",
  description = "Upload a CSV or Excel file or load the interactive demo dataset to unlock real-time BI analytics and ML predictions.",
  highlights = [],
  sampleChips = [],
  onLoadDemo,
  loadingDemo = false,
}: {
  icon?: React.ReactNode;
  badge?: string;
  accent?: keyof typeof ACCENT_MAP;
  title?: string;
  description?: string;
  highlights?: EmptyHighlight[];
  sampleChips?: string[];
  onLoadDemo?: () => void;
  loadingDemo?: boolean;
}) {
  const theme = ACCENT_MAP[accent] || ACCENT_MAP.indigo;

  return (
    <div className={`relative overflow-hidden rounded-3xl border bg-gradient-to-br ${theme.glow} bg-white dark:bg-navy-900/90 p-7 sm:p-10 max-w-4xl mx-auto my-6 shadow-card`}>
      <div className="flex flex-col items-center text-center">
        {badge && (
          <span className={`inline-flex items-center gap-1.5 rounded-full border px-3 py-1 text-xs font-semibold mb-4 ${theme.badge}`}>
            {badge}
          </span>
        )}
        <div className={`w-14 h-14 rounded-2xl border flex items-center justify-center mb-4 ${theme.iconBox}`}>
          {icon || <Database className="w-7 h-7" />}
        </div>
        <h3 className="text-xl sm:text-2xl font-bold text-slate-900 dark:text-white mb-2">{title}</h3>
        <p className="text-sm text-slate-600 dark:text-slate-300 max-w-2xl mb-6 leading-relaxed">{description}</p>

        {sampleChips.length > 0 && (
          <div className="flex flex-wrap items-center justify-center gap-2 mb-6">
            {sampleChips.map((chip) => (
              <span key={chip} className={`rounded-full border px-3 py-1 text-xs font-medium ${theme.chip}`}>
                {chip}
              </span>
            ))}
          </div>
        )}

        {highlights.length > 0 && (
          <div className="grid grid-cols-1 sm:grid-cols-3 gap-3.5 w-full text-left mb-7">
            {highlights.map((item) => (
              <div
                key={item.title}
                className="rounded-2xl border border-slate-200/80 dark:border-white/10 bg-white/80 dark:bg-white/[0.03] p-4"
              >
                <p className="text-xs font-bold text-slate-900 dark:text-white mb-1">{item.title}</p>
                <p className="text-xs text-slate-500 dark:text-slate-400 leading-relaxed">{item.detail}</p>
              </div>
            ))}
          </div>
        )}

        <div className="flex flex-wrap items-center justify-center gap-3">
          <Link
            to="/upload"
            className={`inline-flex items-center gap-2 rounded-xl text-white px-5 py-2.5 text-sm font-semibold shadow-lg transition-all ${theme.btn}`}
          >
            <UploadCloud className="w-4 h-4" />
            Upload CSV / Excel
            <ArrowRight className="w-4 h-4" />
          </Link>
          {onLoadDemo && (
            <button
              onClick={onLoadDemo}
              disabled={loadingDemo}
              className="inline-flex items-center gap-2 rounded-xl border border-slate-200 dark:border-white/15 bg-white dark:bg-white/[0.04] hover:bg-slate-50 dark:hover:bg-white/[0.08] text-slate-700 dark:text-slate-100 px-5 py-2.5 text-sm font-semibold transition-colors disabled:opacity-50"
            >
              <Sparkles className="w-4 h-4 text-indigo-400" />
              {loadingDemo ? "Preparing Demo..." : "Load Demo Dataset"}
            </button>
          )}
        </div>
      </div>
    </div>
  );
}

export function ErrorState({
  message,
  onRetry,
}: {
  message: string;
  onRetry?: () => void;
}) {
  return (
    <div className="rounded-2xl border border-rose-200 dark:border-rose-900/50 bg-rose-50/70 dark:bg-rose-950/20 p-6 text-center max-w-lg mx-auto my-6">
      <AlertTriangle className="w-8 h-8 text-rose-500 mx-auto mb-2" />
      <p className="text-sm font-medium text-rose-800 dark:text-rose-200 mb-4">{message}</p>
      {onRetry && (
        <button
          onClick={onRetry}
          className="rounded-lg bg-rose-600 hover:bg-rose-700 text-white px-4 py-2 text-xs font-medium transition-colors"
        >
          Try Again
        </button>
      )}
    </div>
  );
}

export function StatusBadge({ status }: { status: string }) {
  const styles: Record<string, string> = {
    Completed: "bg-emerald-50 text-emerald-700 border-emerald-200 dark:bg-emerald-950/50 dark:text-emerald-300 dark:border-emerald-800/60",
    Processing: "bg-blue-50 text-blue-700 border-blue-200 dark:bg-blue-950/50 dark:text-blue-300 dark:border-blue-800/60",
    Uploaded: "bg-indigo-50 text-indigo-700 border-indigo-200 dark:bg-indigo-950/50 dark:text-indigo-300 dark:border-indigo-800/60",
    Failed: "bg-rose-50 text-rose-700 border-rose-200 dark:bg-rose-950/50 dark:text-rose-300 dark:border-rose-800/60",
  };
  return (
    <span
      className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium border ${
        styles[status] || styles.Uploaded
      }`}
    >
      {status}
    </span>
  );
}
