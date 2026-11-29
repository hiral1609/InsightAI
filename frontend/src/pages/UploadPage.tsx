import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import { CheckCircle2, Download, FileSpreadsheet, Sparkles, UploadCloud } from "lucide-react";
import { api, getErrorMessage } from "../services/api";
import { useDatasets } from "../hooks/useDataset";
import { useToast } from "../context/ToastContext";
import type { Dataset, DatasetPreview } from "../types";
import { formatBytes } from "../utils/formatters";

const ROLE_OPTIONS = [
  { value: "", label: "Unmapped / Attribute" },
  { value: "date", label: "Date" },
  { value: "revenue", label: "Revenue / Sales" },
  { value: "profit", label: "Profit" },
  { value: "quantity", label: "Quantity" },
  { value: "customer", label: "Customer ID" },
  { value: "product", label: "Product" },
  { value: "category", label: "Category" },
  { value: "region", label: "Region" },
  { value: "order_id", label: "Order ID" },
];

const SAMPLE_FILES = [
  {
    filename: "retail_sales_demo.csv",
    label: "Retail & SaaS Sales (CSV)",
    meta: "1,503 rows ? Clean multi-region sales",
    href: "/samples/retail_sales_demo.csv",
  },
  {
    filename: "ecommerce_orders_messy.csv",
    label: "Messy E-Commerce Orders (CSV)",
    meta: "225 rows ? $ currency, nulls & duplicates",
    href: "/samples/ecommerce_orders_messy.csv",
  },
  {
    filename: "saas_subscriptions_sample.xlsx",
    label: "B2B SaaS Subscriptions (Excel)",
    meta: "180 rows ? .xlsx spreadsheet",
    href: "/samples/saas_subscriptions_sample.xlsx",
  },
];

export default function UploadPage() {
  const { refreshDatasets, setActiveDatasetId, loadDemoDataset } = useDatasets();
  const { addToast } = useToast();
  const navigate = useNavigate();

  const [dragActive, setDragActive] = useState(false);
  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  const [datasetName, setDatasetName] = useState("");
  const [uploading, setUploading] = useState(false);
  const [uploadedDataset, setUploadedDataset] = useState<Dataset | null>(null);
  const [preview, setPreview] = useState<DatasetPreview | null>(null);
  const [mappings, setMappings] = useState<Record<string, string>>({});
  const [savingMap, setSavingMap] = useState(false);

  const validateAndSelect = (file: File) => {
    const ext = file.name.split(".").pop()?.toLowerCase();
    if (!ext || !["csv", "xls", "xlsx"].includes(ext)) {
      addToast("Unsupported format. Please upload a CSV, XLS, or XLSX file.", "error");
      return;
    }
    if (file.size > 50 * 1024 * 1024) {
      addToast("File exceeds 50MB limit.", "error");
      return;
    }
    setSelectedFile(file);
    setDatasetName(file.name.replace(/\.[^/.]+$/, ""));
  };

  const handleUpload = async () => {
    if (!selectedFile) return;
    setUploading(true);
    try {
      const formData = new FormData();
      formData.append("file", selectedFile);
      if (datasetName.trim()) formData.append("name", datasetName.trim());

      const { data } = await api.post<Dataset>("/datasets/upload", formData, {
        headers: { "Content-Type": "multipart/form-data" },
      });
      await refreshDatasets();
      setActiveDatasetId(data.id);
      setUploadedDataset(data);

      const prevRes = await api.get<DatasetPreview>(`/datasets/${data.id}/preview?limit=15`);
      setPreview(prevRes.data);
      const initMap: Record<string, string> = {};
      prevRes.data.columns.forEach((c) => {
        initMap[c.column_name] = c.detected_role || "";
      });
      setMappings(initMap);
      addToast("Dataset uploaded, cleaned, and analyzed!", "success");
    } catch (err) {
      addToast(getErrorMessage(err), "error");
    } finally {
      setUploading(false);
    }
  };

  const handleSaveMappings = async () => {
    if (!uploadedDataset) return;
    setSavingMap(true);
    try {
      const payload: Record<string, string | null> = {};
      Object.entries(mappings).forEach(([k, v]) => {
        payload[k] = v || null;
      });
      await api.patch(`/datasets/${uploadedDataset.id}`, { column_mappings: payload });
      await refreshDatasets();
      addToast("Column mappings saved and analytics recalculated.", "success");
      navigate("/dashboard");
    } catch (err) {
      addToast(getErrorMessage(err), "error");
    } finally {
      setSavingMap(false);
    }
  };

  const handleDemo = async () => {
    setUploading(true);
    try {
      await loadDemoDataset();
      addToast("Demo dataset loaded!", "success");
      navigate("/dashboard");
    } catch (err) {
      addToast(getErrorMessage(err), "error");
    } finally {
      setUploading(false);
    }
  };

  return (
    <div className="space-y-6">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold tracking-tight">Upload & Clean Dataset</h1>
          <p className="text-sm text-slate-500 dark:text-slate-400">
            Supports CSV, XLS, and XLSX up to 50MB with automatic type detection and cleaning.
          </p>
        </div>
        <button
          onClick={handleDemo}
          disabled={uploading}
          className="inline-flex items-center gap-2 rounded-xl border border-slate-200 dark:border-slate-700 bg-white dark:bg-navy-900 hover:bg-slate-50 dark:hover:bg-navy-800 px-4 py-2 text-sm font-medium"
        >
          <Sparkles className="w-4 h-4 text-indigo-500" />
          Load Demo Dataset
        </button>
      </div>

      {/* Dropzone */}
      <div
        onDragOver={(e) => {
          e.preventDefault();
          setDragActive(true);
        }}
        onDragLeave={() => setDragActive(false)}
        onDrop={(e) => {
          e.preventDefault();
          setDragActive(false);
          if (e.dataTransfer.files[0]) validateAndSelect(e.dataTransfer.files[0]);
        }}
        className={`rounded-2xl border-2 border-dashed p-10 text-center transition-colors ${
          dragActive
            ? "border-indigo-500 bg-indigo-50/50 dark:bg-indigo-950/30"
            : "border-slate-300 dark:border-slate-700 bg-white dark:bg-navy-900"
        }`}
      >
        <div className="mx-auto w-12 h-12 rounded-2xl bg-indigo-50 dark:bg-indigo-950/60 text-indigo-600 dark:text-indigo-400 flex items-center justify-center mb-4">
          <UploadCloud className="w-6 h-6" />
        </div>
        <h3 className="text-base font-semibold mb-1">Drag and drop your spreadsheet here</h3>
        <p className="text-xs text-slate-500 dark:text-slate-400 mb-5">CSV, XLS, or XLSX files (max 50MB)</p>
        <label className="inline-flex items-center gap-2 rounded-xl bg-indigo-600 hover:bg-indigo-700 text-white px-5 py-2.5 text-sm font-semibold cursor-pointer">
          Browse File
          <input
            type="file"
            accept=".csv,.xls,.xlsx"
            className="hidden"
            onChange={(e) => {
              if (e.target.files?.[0]) validateAndSelect(e.target.files[0]);
            }}
          />
        </label>

        {selectedFile && (
          <div className="mt-6 max-w-lg mx-auto rounded-xl border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-navy-800 p-4 text-left space-y-3">
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2.5 min-w-0">
                <FileSpreadsheet className="w-5 h-5 text-indigo-600 shrink-0" />
                <div className="min-w-0">
                  <p className="text-sm font-semibold truncate">{selectedFile.name}</p>
                  <p className="text-xs text-slate-500">{formatBytes(selectedFile.size)}</p>
                </div>
              </div>
              <CheckCircle2 className="w-5 h-5 text-emerald-500 shrink-0" />
            </div>
            <div>
              <label className="block text-xs font-medium text-slate-500 mb-1">Dataset Display Name</label>
              <input
                type="text"
                value={datasetName}
                onChange={(e) => setDatasetName(e.target.value)}
                className="w-full rounded-lg border border-slate-200 dark:border-slate-700 bg-white dark:bg-navy-900 px-3 py-1.5 text-sm"
              />
            </div>
            <button
              onClick={handleUpload}
              disabled={uploading}
              className="w-full rounded-xl bg-indigo-600 hover:bg-indigo-700 text-white py-2.5 text-sm font-semibold disabled:opacity-50"
            >
              {uploading ? "Processing & Cleaning..." : "Upload & Run Pipeline"}
            </button>
          </div>
        )}
      </div>

      {/* Downloadable Sample Datasets */}
      <div className="rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-navy-900 p-5 shadow-card">
        <div className="mb-4">
          <h3 className="text-base font-semibold">Download Example Datasets</h3>
          <p className="text-xs text-slate-500 dark:text-slate-400">
            Download a sample CSV or Excel file to your device and upload it above to test cleaning, mapping, and ML analytics.
          </p>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-3.5">
          {SAMPLE_FILES.map((sf) => (
            <a
              key={sf.filename}
              href={sf.href}
              download={sf.filename}
              className="flex items-center justify-between gap-3 rounded-xl border border-slate-200 dark:border-slate-700 bg-slate-50/70 dark:bg-navy-800/70 hover:border-indigo-500 p-3.5 transition-colors"
            >
              <div className="min-w-0">
                <p className="text-sm font-semibold truncate text-slate-900 dark:text-white">{sf.label}</p>
                <p className="text-xs text-slate-500 dark:text-slate-400 truncate mt-0.5">{sf.meta}</p>
              </div>
              <Download className="w-4 h-4 text-indigo-600 dark:text-indigo-400 shrink-0" />
            </a>
          ))}
        </div>
      </div>

      {/* Data Quality Report & Column Mapping */}
      {preview && uploadedDataset && (
        <div className="space-y-6">
          <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
            <div className="rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-navy-900 p-4">
              <p className="text-xs text-slate-500">Cleaned Rows</p>
              <p className="text-xl font-bold tabular-nums mt-1">{preview.quality_report.cleaned_rows?.toLocaleString()}</p>
            </div>
            <div className="rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-navy-900 p-4">
              <p className="text-xs text-slate-500">Missing Values Handled</p>
              <p className="text-xl font-bold tabular-nums mt-1">{preview.quality_report.missing_values_total ?? 0}</p>
            </div>
            <div className="rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-navy-900 p-4">
              <p className="text-xs text-slate-500">Duplicates Removed</p>
              <p className="text-xl font-bold tabular-nums mt-1">{preview.quality_report.duplicate_rows_removed ?? 0}</p>
            </div>
            <div className="rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-navy-900 p-4">
              <p className="text-xs text-slate-500">Completeness Score</p>
              <p className="text-xl font-bold tabular-nums text-emerald-600 mt-1">{preview.quality_report.completeness_score ?? 100}%</p>
            </div>
          </div>

          <div className="rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-navy-900 p-5 shadow-card">
            <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-3 mb-4">
              <div>
                <h3 className="text-base font-semibold">Detected Schema & Column Mapping</h3>
                <p className="text-xs text-slate-500">Review auto-detected column types and override business roles if needed.</p>
              </div>
              <button
                onClick={handleSaveMappings}
                disabled={savingMap}
                className="rounded-xl bg-indigo-600 hover:bg-indigo-700 text-white px-4 py-2 text-xs font-semibold"
              >
                {savingMap ? "Saving..." : "Apply Mappings & Open Dashboard"}
              </button>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-sm">
                <thead>
                  <tr className="border-b border-slate-200 dark:border-slate-800 text-left text-xs text-slate-500">
                    <th className="py-2.5 pr-4">Column</th>
                    <th className="py-2.5 pr-4">Type</th>
                    <th className="py-2.5 pr-4">Missing</th>
                    <th className="py-2.5 pr-4">Unique</th>
                    <th className="py-2.5">Business Role</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-100 dark:divide-slate-800/70">
                  {preview.columns.map((col) => (
                    <tr key={col.id}>
                      <td className="py-2.5 pr-4 font-medium">{col.column_name}</td>
                      <td className="py-2.5 pr-4 text-xs capitalize text-slate-500">{col.detected_type}</td>
                      <td className="py-2.5 pr-4 tabular-nums text-xs">{col.missing_count}</td>
                      <td className="py-2.5 pr-4 tabular-nums text-xs">{col.unique_count}</td>
                      <td className="py-2.5">
                        <select
                          value={mappings[col.column_name] ?? ""}
                          onChange={(e) => setMappings((prev) => ({ ...prev, [col.column_name]: e.target.value }))}
                          className="rounded-lg border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-navy-800 px-2.5 py-1 text-xs"
                        >
                          {ROLE_OPTIONS.map((opt) => (
                            <option key={opt.value} value={opt.value}>{opt.label}</option>
                          ))}
                        </select>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>

          <div className="rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-navy-900 p-5 shadow-card">
            <h3 className="text-base font-semibold mb-3">Data Preview (First 15 Cleaned Rows)</h3>
            <div className="overflow-x-auto">
              <table className="w-full text-xs">
                <thead>
                  <tr className="border-b border-slate-200 dark:border-slate-800 text-left text-slate-500">
                    {preview.columns.map((c) => (
                      <th key={c.column_name} className="py-2 pr-4 whitespace-nowrap">{c.column_name}</th>
                    ))}
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-100 dark:divide-slate-800/70">
                  {preview.preview_rows.map((row, i) => (
                    <tr key={i}>
                      {preview.columns.map((c) => (
                        <td key={c.column_name} className="py-2 pr-4 whitespace-nowrap text-slate-700 dark:text-slate-300">
                          {String(row[c.column_name] ?? "")}
                        </td>
                      ))}
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
