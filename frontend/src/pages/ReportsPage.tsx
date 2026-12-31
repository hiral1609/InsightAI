import React, { useCallback, useEffect, useState } from "react";
import { Download, FileText, Plus } from "lucide-react";
import { EmptyDatasetState, StatusBadge } from "../components/ui/Common";
import { useToast } from "../context/ToastContext";
import { useDatasets } from "../hooks/useDataset";
import { api, getErrorMessage } from "../services/api";
import type { ReportItem } from "../types";
import { formatDate } from "../utils/formatters";

export default function ReportsPage() {
  const { activeDataset, loadDemoDataset } = useDatasets();
  const { addToast } = useToast();
  const [reports, setReports] = useState<ReportItem[]>([]);
  const [title, setTitle] = useState("");
  const [generating, setGenerating] = useState(false);

  const fetchReports = useCallback(async () => {
    try {
      const { data } = await api.get<ReportItem[]>("/reports");
      setReports(data);
    } catch (err) {
      addToast(getErrorMessage(err), "error");
    }
  }, [addToast]);

  useEffect(() => {
    fetchReports();
  }, [fetchReports]);

  useEffect(() => {
    if (activeDataset) {
      setTitle(`${activeDataset.name} Executive Report`);
    }
  }, [activeDataset]);

  const handleGenerate = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!activeDataset) return;
    setGenerating(true);
    try {
      await api.post(`/reports/${activeDataset.id}`, { title: title.trim() || undefined });
      addToast("Executive PDF report generated!", "success");
      await fetchReports();
    } catch (err) {
      addToast(getErrorMessage(err), "error");
    } finally {
      setGenerating(false);
    }
  };

  const handleDownload = async (report: ReportItem) => {
    try {
      const res = await api.get(`/reports/${report.id}/download`, { responseType: "blob" });
      const url = window.URL.createObjectURL(new Blob([res.data], { type: "application/pdf" }));
      const link = document.createElement("a");
      link.href = url;
      link.setAttribute("download", `${report.title.replace(/[^a-zA-Z0-9_-]/g, "_")}.pdf`);
      document.body.appendChild(link);
      link.click();
      link.remove();
      window.URL.revokeObjectURL(url);
    } catch (err) {
      addToast(getErrorMessage(err), "error");
    }
  };

  if (!activeDataset && reports.length === 0) {
    return (
      <EmptyDatasetState
        accent="indigo"
        icon={<FileText className="w-7 h-7" />}
        badge="ReportLab + Matplotlib PDF Studio"
        title="No Executive PDF Reports Generated Yet"
        description="Load a dataset to compile board-ready multi-page PDF reports with KPI summary tables, forecast intervals, RFM clusters, and strategic recommendations."
        sampleChips={["KPI Scorecards", "Sales Trend Plots", "RFM Breakdown", "Downloadable PDF"]}
        highlights={[
          { title: "Multi-Section Print Layout", detail: "Combines verified KPI tables, analytics commentary, and high-DPI Matplotlib charts." },
          { title: "One-Click Export History", detail: "Every generated briefing is archived per account so you can download it anytime." },
          { title: "Cloud & Local Storage", detail: "Streams PDF binaries cleanly over REST via ReportLab and StorageService." },
        ]}
        onLoadDemo={loadDemoDataset}
      />
    );
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold tracking-tight flex items-center gap-2">
          <FileText className="w-6 h-6 text-indigo-600" /> Executive PDF Reports
        </h1>
        <p className="text-sm text-slate-500 dark:text-slate-400">
          Generate downloadable PDF reports featuring KPI summaries, charts, forecasting, segmentation, anomalies, and AI recommendations.
        </p>
      </div>

      {activeDataset && (
        <form onSubmit={handleGenerate} className="rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-navy-900 p-5 shadow-card flex flex-col sm:flex-row items-stretch sm:items-end gap-3">
          <div className="flex-1">
            <label className="block text-xs font-semibold text-slate-600 dark:text-slate-300 mb-1.5">
              Report Title (for {activeDataset.name})
            </label>
            <input
              type="text"
              value={title}
              onChange={(e) => setTitle(e.target.value)}
              placeholder="Q4 Executive Business Review"
              className="w-full rounded-xl border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-navy-800 px-3.5 py-2 text-sm"
            />
          </div>
          <button
            type="submit"
            disabled={generating}
            className="inline-flex items-center justify-center gap-2 rounded-xl bg-indigo-600 hover:bg-indigo-700 text-white px-5 py-2.5 text-sm font-semibold disabled:opacity-50"
          >
            <Plus className="w-4 h-4" />
            {generating ? "Generating PDF..." : "Generate PDF Report"}
          </button>
        </form>
      )}

      <div className="rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-navy-900 shadow-card overflow-hidden">
        <div className="px-5 py-4 border-b border-slate-200 dark:border-slate-800">
          <h3 className="text-base font-semibold">Generated Reports</h3>
        </div>
        {reports.length === 0 ? (
          <div className="p-8 text-center text-sm text-slate-500">No reports generated yet. Create your first executive PDF above.</div>
        ) : (
          <div className="divide-y divide-slate-100 dark:divide-slate-800">
            {reports.map((rep) => (
              <div key={rep.id} className="px-5 py-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3">
                <div>
                  <p className="text-sm font-semibold text-slate-900 dark:text-white">{rep.title}</p>
                  <p className="text-xs text-slate-500 mt-0.5">Created {formatDate(rep.created_at)}</p>
                </div>
                <div className="flex items-center gap-3">
                  <StatusBadge status={rep.status} />
                  <button
                    onClick={() => handleDownload(rep)}
                    className="inline-flex items-center gap-1.5 rounded-xl border border-slate-200 dark:border-slate-700 hover:bg-slate-50 dark:hover:bg-navy-800 px-3.5 py-2 text-xs font-semibold"
                  >
                    <Download className="w-3.5 h-3.5 text-indigo-600" />
                    Download PDF
                  </button>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
