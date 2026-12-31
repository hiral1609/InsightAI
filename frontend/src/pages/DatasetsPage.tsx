import React, { useMemo, useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import {
  Check, Database, Edit2, ExternalLink, FileSpreadsheet, FolderOpen,
  History, RefreshCw, Search, Sparkles, Trash2, UploadCloud, X,
} from "lucide-react";
import { StatusBadge } from "../components/ui/Common";
import { useAuth } from "../context/AuthContext";
import { useToast } from "../context/ToastContext";
import { useDatasets } from "../hooks/useDataset";
import { api, getErrorMessage } from "../services/api";
import type { Dataset } from "../types";
import { formatBytes, formatDate } from "../utils/formatters";

export default function DatasetsPage() {
  const { user } = useAuth();
  const { datasets, loading, activeDataset, setActiveDatasetId, refreshDatasets, loadDemoDataset } = useDatasets();
  const { addToast } = useToast();
  const navigate = useNavigate();

  const [search, setSearch] = useState("");
  const [editingId, setEditingId] = useState<number | null>(null);
  const [editName, setEditName] = useState("");
  const [busyId, setBusyId] = useState<number | null>(null);
  const [loadingDemo, setLoadingDemo] = useState(false);

  const filtered = useMemo(() => {
    const q = search.trim().toLowerCase();
    if (!q) return datasets;
    return datasets.filter(
      (ds) =>
        ds.name.toLowerCase().includes(q) ||
        ds.original_filename.toLowerCase().includes(q)
    );
  }, [datasets, search]);

  const totalRows = useMemo(
    () => datasets.reduce((acc, d) => acc + (d.row_count || 0), 0),
    [datasets]
  );
  const completedCount = useMemo(
    () => datasets.filter((d) => d.status === "Completed").length,
    [datasets]
  );
  const avgCompleteness = useMemo(() => {
    const scores = datasets
      .map((d) => d.quality_report?.completeness_score)
      .filter((v): v is number => typeof v === "number");
    if (scores.length === 0) return null;
    return (scores.reduce((a, b) => a + b, 0) / scores.length).toFixed(1);
  }, [datasets]);

  const handleOpen = (ds: Dataset) => {
    setActiveDatasetId(ds.id);
    navigate("/dashboard");
  };

  const handleDemo = async () => {
    setLoadingDemo(true);
    try {
      await loadDemoDataset();
      addToast("Demo dataset loaded into your history!", "success");
    } catch (err) {
      addToast(getErrorMessage(err), "error");
    } finally {
      setLoadingDemo(false);
    }
  };

  const handleRename = async (id: number) => {
    if (!editName.trim()) return;
    setBusyId(id);
    try {
      await api.patch(`/datasets/${id}`, { name: editName.trim() });
      await refreshDatasets();
      setEditingId(null);
      addToast("Dataset renamed.", "success");
    } catch (err) {
      addToast(getErrorMessage(err), "error");
    } finally {
      setBusyId(null);
    }
  };

  const handleReanalyze = async (id: number) => {
    setBusyId(id);
    try {
      await api.post(`/datasets/${id}/reanalyze`);
      await refreshDatasets();
      addToast("Dataset re-analyzed successfully.", "success");
    } catch (err) {
      addToast(getErrorMessage(err), "error");
    } finally {
      setBusyId(null);
    }
  };

  const handleDelete = async (id: number) => {
    setBusyId(id);
    try {
      await api.delete(`/datasets/${id}`);
      await refreshDatasets();
      addToast("Dataset deleted.", "info");
    } catch (err) {
      addToast(getErrorMessage(err), "error");
    } finally {
      setBusyId(null);
    }
  };

  return (
    <div className="space-y-6">
      {/* Attractive Gradient Header */}
      <div className="relative overflow-hidden rounded-3xl border border-indigo-400/20 bg-gradient-to-r from-[#131033] via-[#191542] to-[#0E1D3B] p-6 sm:p-7 text-white shadow-card">
        <div className="flex flex-col lg:flex-row lg:items-center lg:justify-between gap-5">
          <div>
            <div className="inline-flex items-center gap-2 rounded-full border border-indigo-400/30 bg-indigo-500/20 px-3 py-1 text-xs font-semibold text-indigo-200 mb-3">
              <Database className="w-3.5 h-3.5" />
              Account History {user?.email ? `· ${user.email}` : ""}
            </div>
            <h1 className="text-2xl sm:text-3xl font-bold tracking-tight flex items-center gap-2.5">
              <History className="w-7 h-7 text-indigo-300" /> Database &amp; Dataset History
            </h1>
            <p className="text-sm text-slate-300 mt-1">
              Inspect all spreadsheets uploaded under your user ID, check data quality scores, re-analyze schemas, or launch into your dashboard.
            </p>
          </div>
          <div className="flex flex-wrap items-center gap-2.5 shrink-0">
            <Link
              to="/upload"
              className="inline-flex items-center gap-2 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white px-4 py-2.5 text-sm font-semibold shadow-lg transition-colors"
            >
              <UploadCloud className="w-4 h-4" /> Upload Dataset
            </Link>
            <button
              onClick={handleDemo}
              disabled={loadingDemo}
              className="inline-flex items-center gap-2 rounded-xl border border-white/20 bg-white/10 hover:bg-white/15 text-white px-4 py-2.5 text-sm font-semibold transition-colors disabled:opacity-50"
            >
              <Sparkles className="w-4 h-4 text-amber-300" />
              {loadingDemo ? "Loading..." : "Load Demo Dataset"}
            </button>
          </div>
        </div>
      </div>

      {/* Account Dataset Metrics Strip */}
      <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
        {[
          { label: "Total Datasets", value: `${datasets.length}`, accent: "text-indigo-500" },
          { label: "Total Rows Stored", value: totalRows.toLocaleString(), accent: "text-cyan-500" },
          { label: "Completed Runs", value: `${completedCount}`, accent: "text-emerald-500" },
          { label: "Avg Quality Score", value: avgCompleteness ? `${avgCompleteness}%` : "No Data", accent: "text-purple-500" },
        ].map((card) => (
          <div
            key={card.label}
            className="rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-navy-900 p-4 sm:p-5 shadow-card"
          >
            <p className="text-xs font-medium text-slate-500 dark:text-slate-400">{card.label}</p>
            <p className={`text-2xl font-bold mt-1 tabular-nums ${card.accent}`}>{card.value}</p>
          </div>
        ))}
      </div>

      {/* History Content vs Explicit "No Data" Empty State */}
      {loading ? (
        <div className="rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-navy-900 p-10 text-center text-sm text-slate-500">
          Loading dataset history for your account...
        </div>
      ) : datasets.length === 0 ? (
        <div className="rounded-3xl border border-dashed border-slate-300 dark:border-slate-700 bg-white dark:bg-navy-900/70 p-10 sm:p-12 text-center shadow-card">
          <div className="mx-auto w-14 h-14 rounded-2xl bg-slate-100 dark:bg-white/[0.05] border border-slate-200 dark:border-white/10 flex items-center justify-center text-slate-400 mb-4">
            <FolderOpen className="w-7 h-7" />
          </div>
          <span className="inline-block rounded-full bg-slate-100 dark:bg-white/[0.06] px-3 py-1 text-xs font-semibold text-slate-500 dark:text-slate-300 mb-3">
            No Data
          </span>
          <h3 className="text-xl font-bold text-slate-900 dark:text-white mb-2">
            No Dataset History Found for This Account
          </h3>
          <p className="text-sm text-slate-500 dark:text-slate-400 max-w-lg mx-auto mb-6">
            No files have been uploaded under{" "}
            <span className="font-semibold text-slate-700 dark:text-slate-200">{user?.email || "your user ID"}</span> yet.
            Upload a CSV/Excel workbook or load the built-in Demo Dataset to inspect history records here.
          </p>
          <div className="flex flex-wrap items-center justify-center gap-3">
            <Link
              to="/upload"
              className="inline-flex items-center gap-2 rounded-xl bg-indigo-600 hover:bg-indigo-700 text-white px-5 py-2.5 text-sm font-semibold transition-colors"
            >
              <UploadCloud className="w-4 h-4" /> Upload First Dataset
            </Link>
            <button
              onClick={handleDemo}
              disabled={loadingDemo}
              className="inline-flex items-center gap-2 rounded-xl border border-slate-200 dark:border-slate-700 bg-white dark:bg-navy-800 hover:bg-slate-50 dark:hover:bg-navy-700 text-slate-700 dark:text-slate-200 px-5 py-2.5 text-sm font-semibold transition-colors disabled:opacity-50"
            >
              <Sparkles className="w-4 h-4 text-indigo-500" />
              {loadingDemo ? "Preparing Demo..." : "Try Demo Dataset"}
            </button>
          </div>
        </div>
      ) : (
        <div className="rounded-3xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-navy-900 shadow-card overflow-hidden">
          <div className="p-4 sm:p-5 border-b border-slate-200 dark:border-slate-800 flex flex-col sm:flex-row sm:items-center sm:justify-between gap-3">
            <div>
              <h2 className="text-base font-bold text-slate-900 dark:text-white">
                Saved Datasets ({filtered.length})
              </h2>
              <p className="text-xs text-slate-500 dark:text-slate-400">
                Click Open on any record to set it as your active workspace across Dashboard, Forecasting, RFM, Anomalies &amp; Reports.
              </p>
            </div>
            <div className="relative w-full sm:w-64">
              <Search className="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2" />
              <input
                type="text"
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                placeholder="Search datasets..."
                className="w-full rounded-xl border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-navy-800 pl-9 pr-3 py-2 text-xs text-slate-900 dark:text-white focus:outline-none focus:ring-2 focus:ring-indigo-500"
              />
            </div>
          </div>

          <div className="overflow-x-auto">
            <table className="w-full text-sm">
              <thead>
                <tr className="border-b border-slate-200 dark:border-slate-800 text-left text-xs uppercase tracking-wider text-slate-500 bg-slate-50/70 dark:bg-navy-800/50">
                  <th className="py-3 px-4">Dataset</th>
                  <th className="py-3 px-4">Shape</th>
                  <th className="py-3 px-4">Quality Score</th>
                  <th className="py-3 px-4">Size</th>
                  <th className="py-3 px-4">Status</th>
                  <th className="py-3 px-4">Uploaded</th>
                  <th className="py-3 px-4 text-right">Actions</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100 dark:divide-slate-800">
                {filtered.map((ds) => {
                  const score = ds.quality_report?.completeness_score;
                  const isActive = activeDataset?.id === ds.id;
                  return (
                    <tr
                      key={ds.id}
                      className={`hover:bg-slate-50/70 dark:hover:bg-navy-800/40 transition-colors ${
                        isActive ? "bg-indigo-50/40 dark:bg-indigo-950/20" : ""
                      }`}
                    >
                      <td className="py-3.5 px-4">
                        <div className="flex items-center gap-3">
                          <div className="w-9 h-9 rounded-xl bg-indigo-500/15 text-indigo-500 flex items-center justify-center shrink-0">
                            <FileSpreadsheet className="w-4 h-4" />
                          </div>
                          <div>
                            {editingId === ds.id ? (
                              <div className="flex items-center gap-1.5">
                                <input
                                  value={editName}
                                  onChange={(e) => setEditName(e.target.value)}
                                  className="rounded-lg border border-slate-300 dark:border-slate-600 bg-white dark:bg-navy-800 px-2 py-1 text-xs"
                                />
                                <button onClick={() => handleRename(ds.id)} className="p-1 text-emerald-600">
                                  <Check className="w-4 h-4" />
                                </button>
                                <button onClick={() => setEditingId(null)} className="p-1 text-slate-400">
                                  <X className="w-4 h-4" />
                                </button>
                              </div>
                            ) : (
                              <div className="flex items-center gap-2">
                                <span className="font-semibold text-slate-900 dark:text-white">{ds.name}</span>
                                {isActive && (
                                  <span className="rounded-full bg-indigo-500/15 border border-indigo-400/30 px-2 py-0.5 text-[10px] font-bold text-indigo-500">
                                    Active
                                  </span>
                                )}
                                {ds.is_demo === 1 && (
                                  <span className="rounded-full bg-purple-500/15 px-2 py-0.5 text-[10px] font-semibold text-purple-400">
                                    Demo
                                  </span>
                                )}
                              </div>
                            )}
                            <p className="text-xs text-slate-500">{ds.original_filename}</p>
                          </div>
                        </div>
                      </td>
                      <td className="py-3.5 px-4 tabular-nums text-xs text-slate-600 dark:text-slate-300">
                        <span className="font-semibold">{ds.row_count.toLocaleString()}</span> rows ·{" "}
                        <span>{ds.column_count}</span> cols
                      </td>
                      <td className="py-3.5 px-4">
                        {typeof score === "number" ? (
                          <div className="w-28 space-y-1">
                            <div className="flex justify-between text-[11px] font-semibold tabular-nums">
                              <span className="text-emerald-500">{score.toFixed(1)}%</span>
                            </div>
                            <div className="h-1.5 rounded-full bg-slate-200 dark:bg-slate-800 overflow-hidden">
                              <div
                                className="h-full rounded-full bg-gradient-to-r from-indigo-500 to-emerald-500"
                                style={{ width: `${Math.min(100, Math.max(0, score))}%` }}
                              />
                            </div>
                          </div>
                        ) : (
                          <span className="text-xs text-slate-400">—</span>
                        )}
                      </td>
                      <td className="py-3.5 px-4 tabular-nums text-xs text-slate-500">
                        {formatBytes(ds.file_size)}
                      </td>
                      <td className="py-3.5 px-4">
                        <StatusBadge status={ds.status} />
                      </td>
                      <td className="py-3.5 px-4 text-xs text-slate-500">
                        {formatDate(ds.created_at)}
                      </td>
                      <td className="py-3.5 px-4 text-right">
                        <div className="inline-flex items-center gap-1">
                          <button
                            onClick={() => handleOpen(ds)}
                            title="Open in Dashboard"
                            className="inline-flex items-center gap-1 rounded-lg bg-indigo-500/10 hover:bg-indigo-500/20 text-indigo-500 px-2.5 py-1.5 text-xs font-semibold transition-colors"
                          >
                            <ExternalLink className="w-3.5 h-3.5" /> Open
                          </button>
                          <button
                            onClick={() => {
                              setEditingId(ds.id);
                              setEditName(ds.name);
                            }}
                            title="Rename dataset"
                            className="p-1.5 rounded-lg text-slate-500 hover:bg-slate-100 dark:hover:bg-navy-800"
                          >
                            <Edit2 className="w-4 h-4" />
                          </button>
                          <button
                            onClick={() => handleReanalyze(ds.id)}
                            disabled={busyId === ds.id}
                            title="Re-analyze dataset"
                            className="p-1.5 rounded-lg text-slate-500 hover:bg-slate-100 dark:hover:bg-navy-800 disabled:opacity-50"
                          >
                            <RefreshCw className={`w-4 h-4 ${busyId === ds.id ? "animate-spin" : ""}`} />
                          </button>
                          <button
                            onClick={() => handleDelete(ds.id)}
                            disabled={busyId === ds.id}
                            title="Delete dataset"
                            className="p-1.5 rounded-lg text-rose-500 hover:bg-rose-50 dark:hover:bg-rose-950/30 disabled:opacity-50"
                          >
                            <Trash2 className="w-4 h-4" />
                          </button>
                        </div>
                      </td>
                    </tr>
                  );
                })}
                {filtered.length === 0 && (
                  <tr>
                    <td colSpan={7} className="py-8 text-center text-xs text-slate-500">
                      No Data matching &ldquo;{search}&rdquo;.
                    </td>
                  </tr>
                )}
              </tbody>
            </table>
          </div>
        </div>
      )}
    </div>
  );
}
