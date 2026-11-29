import React from "react";
import { AlertTriangle, Database, Sparkles } from "lucide-react";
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

export function EmptyDatasetState({
  title = "No Dataset Selected",
  description = "Upload a CSV or Excel file or load the interactive demo dataset to unlock real-time BI analytics and ML predictions.",
  onLoadDemo,
  loadingDemo = false,
}: {
  title?: string;
  description?: string;
  onLoadDemo?: () => void;
  loadingDemo?: boolean;
}) {
  return (
    <div className="rounded-2xl border border-dashed border-slate-300 dark:border-slate-700 bg-white dark:bg-navy-800/50 p-10 text-center max-w-xl mx-auto my-8">
      <div className="mx-auto w-12 h-12 rounded-2xl bg-indigo-50 dark:bg-indigo-950/60 flex items-center justify-center text-indigo-600 dark:text-indigo-400 mb-4">
        <Database className="w-6 h-6" />
      </div>
      <h3 className="text-lg font-semibold text-slate-900 dark:text-white mb-2">{title}</h3>
      <p className="text-sm text-slate-500 dark:text-slate-400 mb-6">{description}</p>
      <div className="flex flex-wrap items-center justify-center gap-3">
        <Link
          to="/upload"
          className="inline-flex items-center gap-2 rounded-xl bg-indigo-600 hover:bg-indigo-700 text-white px-4 py-2.5 text-sm font-medium transition-colors"
        >
          Upload Dataset
        </Link>
        {onLoadDemo && (
          <button
            onClick={onLoadDemo}
            disabled={loadingDemo}
            className="inline-flex items-center gap-2 rounded-xl border border-slate-200 dark:border-slate-700 bg-white dark:bg-navy-800 hover:bg-slate-50 dark:hover:bg-navy-700 text-slate-700 dark:text-slate-200 px-4 py-2.5 text-sm font-medium transition-colors disabled:opacity-50"
          >
            <Sparkles className="w-4 h-4 text-indigo-500" />
            {loadingDemo ? "Preparing Demo..." : "Explore Demo Dataset"}
          </button>
        )}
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
