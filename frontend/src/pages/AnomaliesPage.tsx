import React, { useCallback, useEffect, useState } from "react";
import { Activity, AlertTriangle } from "lucide-react";
import {
  CartesianGrid, Legend, Line, LineChart, ResponsiveContainer, Tooltip, XAxis, YAxis,
} from "recharts";
import { CardSkeleton, EmptyDatasetState, ErrorState } from "../components/ui/Common";
import { useDatasets } from "../hooks/useDataset";
import { api, getErrorMessage } from "../services/api";
import type { AnomalyResponse } from "../types";
import { formatCompactCurrency, formatCurrency } from "../utils/formatters";

export default function AnomaliesPage() {
  const { activeDataset, loadDemoDataset } = useDatasets();
  const [contamination, setContamination] = useState(0.05);
  const [data, setData] = useState<AnomalyResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const runDetection = useCallback(async () => {
    if (!activeDataset) return;
    setLoading(true);
    setError(null);
    try {
      const res = await api.post<AnomalyResponse>(`/anomalies/${activeDataset.id}`, { contamination });
      setData(res.data);
    } catch (err) {
      setError(getErrorMessage(err));
    } finally {
      setLoading(false);
    }
  }, [activeDataset, contamination]);

  useEffect(() => {
    runDetection();
  }, [runDetection]);

  if (!activeDataset) {
    return (
      <EmptyDatasetState
        accent="amber"
        icon={<Activity className="w-7 h-7" />}
        badge="Track C · Isolation Forest & Z-Score Radar"
        title="Revenue Anomaly Detection is Ready"
        description="Upload transactional sales data or load the demo workspace to scan daily timelines for unusual promotional spikes, bulk enterprise orders, or sudden drops."
        sampleChips={["Isolation Forest", "Rolling Z-Score", "1.5x IQR Guard", "Severity Badges"]}
        highlights={[
          { title: "Hybrid Outlier Detection", detail: "Combines Isolation Forest tree depth with rolling statistical Z-score & IQR bounds." },
          { title: "Severity Ranking", detail: "Tags every flagged date as High, Medium, or Low severity with exact % deviation." },
          { title: "Plain-English Explanations", detail: "Highlights expected vs actual daily revenue and key driver explanations automatically." },
        ]}
        onLoadDemo={loadDemoDataset}
      />
    );
  }
  if (loading && !data) return <CardSkeleton className="h-72" />;
  if (error) return <ErrorState message={error} onRetry={runDetection} />;
  if (!data) return null;

  const severityStyles: Record<string, string> = {
    High: "bg-rose-50 text-rose-700 border-rose-200 dark:bg-rose-950/60 dark:text-rose-300 dark:border-rose-800/60",
    Medium: "bg-amber-50 text-amber-700 border-amber-200 dark:bg-amber-950/60 dark:text-amber-300 dark:border-amber-800/60",
    Low: "bg-blue-50 text-blue-700 border-blue-200 dark:bg-blue-950/60 dark:text-blue-300 dark:border-blue-800/60",
  };

  return (
    <div className="space-y-6">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold tracking-tight flex items-center gap-2">
            <Activity className="w-6 h-6 text-indigo-600" /> Anomaly Detection
          </h1>
          <p className="text-sm text-slate-500 dark:text-slate-400">
            Method: <span className="font-medium text-slate-700 dark:text-slate-200">{data.method_used}</span> • {data.total_anomalies} anomalies detected
          </p>
        </div>

        <div className="flex items-center gap-2.5 text-xs">
          <span className="text-slate-500 font-medium">Sensitivity:</span>
          <select
            value={contamination}
            onChange={(e) => setContamination(Number(e.target.value))}
            className="rounded-xl border border-slate-200 dark:border-slate-700 bg-white dark:bg-navy-900 px-3 py-2 font-medium"
          >
            <option value={0.03}>Conservative (3%)</option>
            <option value={0.05}>Balanced (5%)</option>
            <option value={0.1}>Sensitive (10%)</option>
          </select>
        </div>
      </div>

      {data.timeline.length > 0 && (
        <div className="rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-navy-900 p-5 shadow-card">
          <h3 className="text-base font-semibold mb-1">Actual vs. Expected Revenue Timeline</h3>
          <p className="text-xs text-slate-500 mb-4">Points diverging sharply from rolling median baseline are flagged.</p>
          <div className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={data.timeline}>
                <CartesianGrid strokeDasharray="3 3" stroke="#E2E8F0" opacity={0.4} />
                <XAxis dataKey="date" tick={{ fontSize: 11, fill: "#94A3B8" }} minTickGap={24} />
                <YAxis tick={{ fontSize: 11, fill: "#94A3B8" }} tickFormatter={(v) => formatCompactCurrency(v)} />
                <Tooltip formatter={(val: number) => formatCurrency(val)} />
                <Legend />
                <Line type="monotone" dataKey="expected" stroke="#94A3B8" strokeDasharray="4 4" strokeWidth={1.8} dot={false} name="Expected Baseline" />
                <Line
                  type="monotone"
                  dataKey="actual"
                  stroke="#4F46E5"
                  strokeWidth={2}
                  name="Actual Revenue"
                  dot={(props: { cx?: number; cy?: number; payload?: { is_anomaly?: boolean } }) =>
                    props.payload?.is_anomaly && props.cx && props.cy ? (
                      <circle cx={props.cx} cy={props.cy} r={5} fill="#EF4444" stroke="#FFFFFF" strokeWidth={1.5} />
                    ) : <g />
                  }
                />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>
      )}

      <div className="space-y-3">
        {data.anomalies.map((anom, idx) => (
          <div key={idx} className="rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-navy-900 p-5 shadow-card flex flex-col sm:flex-row sm:items-center justify-between gap-4">
            <div className="space-y-1">
              <div className="flex items-center gap-2.5">
                <span className={`px-2.5 py-0.5 rounded-full text-xs font-semibold border ${severityStyles[anom.severity] || severityStyles.Low}`}>
                  {anom.severity}
                </span>
                <span className="text-sm font-bold text-slate-900 dark:text-white">{anom.date}</span>
                <span className="text-xs text-slate-500">• {anom.metric}</span>
              </div>
              <p className="text-sm text-slate-600 dark:text-slate-300">{anom.explanation}</p>
            </div>
            <div className="flex items-center gap-6 shrink-0 text-right">
              <div>
                <p className="text-[11px] text-slate-400">Expected</p>
                <p className="text-sm font-semibold tabular-nums">{formatCurrency(anom.expected_value)}</p>
              </div>
              <div>
                <p className="text-[11px] text-slate-400">Actual</p>
                <p className="text-sm font-bold tabular-nums text-rose-600 dark:text-rose-400">{formatCurrency(anom.actual_value)}</p>
              </div>
            </div>
          </div>
        ))}
        {data.anomalies.length === 0 && (
          <div className="rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-navy-900 p-8 text-center text-sm text-slate-500">
            <AlertTriangle className="w-6 h-6 text-slate-400 mx-auto mb-2" />
            No significant anomalies detected at the current sensitivity threshold.
          </div>
        )}
      </div>
    </div>
  );
}
