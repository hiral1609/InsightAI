import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import { Check, Edit2, ExternalLink, History, RefreshCw, Trash2, X } from "lucide-react";
import { EmptyDatasetState, StatusBadge } from "../components/ui/Common";
import { useToast } from "../context/ToastContext";
import { useDatasets } from "../hooks/useDataset";
import { api, getErrorMessage } from "../services/api";
import type { Dataset } from "../types";
import { formatBytes, formatDate } from "../utils/formatters";

export default function DatasetsPage() {
  const { datasets, setActiveDatasetId, refreshDatasets, loadDemoDataset } = useDatasets();
  const { addToast } = useToast();
  const navigate = useNavigate();

  const [editingId, setEditingId] = useState<number | null>(null);
  const [editName, setEditName] = useState("");
  const [busyId, setBusyId] = useState<number | null>(null);

  const handleOpen = (ds: Dataset) => {
    setActiveDatasetId(ds.id);
    navigate("/dashboard");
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

  if (datasets.length === 0) {
    return <EmptyDatasetState onLoadDemo={loadDemoDataset} />;
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold tracking-tight flex items-center gap-2">
          <History className="w-6 h-6 text-indigo-600" /> Dataset History
        </h1>
        <p className="text-sm text-slate-500 dark:text-slate-400">
          Manage uploaded spreadsheets, inspect processing statuses, rename, re-analyze, or delete datasets.
        </p>
      </div>

      <div className="rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-navy-900 shadow-card overflow-hidden">
        <div className="overflow-x-auto">
          <table className="w-full text-sm">
            <thead>
              <tr className="border-b border-slate-200 dark:border-slate-800 text-left text-xs text-slate-500 bg-slate-50/70 dark:bg-navy-800/50">
                <th className="py-3 px-4">Dataset Name</th>
                <th className="py-3 px-4">File</th>
                <th className="py-3 px-4">Rows</th>
                <th className="py-3 px-4">Size</th>
                <th className="py-3 px-4">Status</th>
                <th className="py-3 px-4">Uploaded</th>
                <th className="py-3 px-4 text-right">Actions</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100 dark:divide-slate-800">
              {datasets.map((ds) => (
                <tr key={ds.id} className="hover:bg-slate-50/60 dark:hover:bg-navy-800/40">
                  <td className="py-3.5 px-4 font-semibold">
                    {editingId === ds.id ? (
                      <div className="flex items-center gap-1.5">
                        <input
                          value={editName}
                          onChange={(e) => setEditName(e.target.value)}
                          className="rounded-lg border border-slate-300 dark:border-slate-600 bg-white dark:bg-navy-800 px-2 py-1 text-xs"
                        />
                        <button onClick={() => handleRename(ds.id)} className="p-1 text-emerald-600"><Check className="w-4 h-4" /></button>
                        <button onClick={() => setEditingId(null)} className="p-1 text-slate-400"><X className="w-4 h-4" /></button>
                      </div>
                    ) : (
                      <span>{ds.name}</span>
                    )}
                  </td>
                  <td className="py-3.5 px-4 text-xs text-slate-500">{ds.original_filename}</td>
                  <td className="py-3.5 px-4 tabular-nums text-xs">{ds.row_count.toLocaleString()}</td>
                  <td className="py-3.5 px-4 tabular-nums text-xs text-slate-500">{formatBytes(ds.file_size)}</td>
                  <td className="py-3.5 px-4"><StatusBadge status={ds.status} /></td>
                  <td className="py-3.5 px-4 text-xs text-slate-500">{formatDate(ds.created_at)}</td>
                  <td className="py-3.5 px-4">
                    <div className="flex items-center justify-end gap-1.5">
                      <button
                        onClick={() => handleOpen(ds)}
                        className="inline-flex items-center gap-1 rounded-lg bg-indigo-50 dark:bg-indigo-950/60 text-indigo-700 dark:text-indigo-300 px-2.5 py-1.5 text-xs font-semibold hover:bg-indigo-100"
                      >
                        <ExternalLink className="w-3.5 h-3.5" /> Open
                      </button>
                      <button
                        onClick={() => {
                          setEditingId(ds.id);
                          setEditName(ds.name);
                        }}
                        title="Rename"
                        className="p-1.5 rounded-lg text-slate-500 hover:bg-slate-100 dark:hover:bg-navy-800"
                      >
                        <Edit2 className="w-3.5 h-3.5" />
                      </button>
                      <button
                        onClick={() => handleReanalyze(ds.id)}
                        disabled={busyId === ds.id}
                        title="Re-analyze"
                        className="p-1.5 rounded-lg text-slate-500 hover:bg-slate-100 dark:hover:bg-navy-800"
                      >
                        <RefreshCw className={`w-3.5 h-3.5 ${busyId === ds.id ? "animate-spin" : ""}`} />
                      </button>
                      <button
                        onClick={() => handleDelete(ds.id)}
                        disabled={busyId === ds.id}
                        title="Delete"
                        className="p-1.5 rounded-lg text-rose-500 hover:bg-rose-50 dark:hover:bg-rose-950/40"
                      >
                        <Trash2 className="w-3.5 h-3.5" />
                      </button>
                    </div>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
