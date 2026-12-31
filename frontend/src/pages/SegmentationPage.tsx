import React, { useCallback, useEffect, useState } from "react";
import { Users } from "lucide-react";
import {
  Bar, BarChart, CartesianGrid, Cell, Legend, ResponsiveContainer, Scatter, ScatterChart, Tooltip, XAxis, YAxis, ZAxis,
} from "recharts";
import { CardSkeleton, EmptyDatasetState, ErrorState } from "../components/ui/Common";
import { useDatasets } from "../hooks/useDataset";
import { api, getErrorMessage } from "../services/api";
import type { SegmentationResponse } from "../types";
import { formatCompactCurrency, formatCurrency } from "../utils/formatters";

const SEGMENT_COLORS: Record<string, string> = {
  "VIP Customers": "#4F46E5",
  "Loyal Customers": "#2563EB",
  "Potential Customers": "#10B981",
  "At-Risk Customers": "#F59E0B",
  "Lost Customers": "#EF4444",
};

export default function SegmentationPage() {
  const { activeDataset, loadDemoDataset } = useDatasets();
  const [data, setData] = useState<SegmentationResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const runSegmentation = useCallback(async () => {
    if (!activeDataset) return;
    setLoading(true);
    setError(null);
    try {
      const res = await api.post<SegmentationResponse>(`/segmentation/${activeDataset.id}`, {});
      setData(res.data);
    } catch (err) {
      setError(getErrorMessage(err));
    } finally {
      setLoading(false);
    }
  }, [activeDataset]);

  useEffect(() => {
    runSegmentation();
  }, [runSegmentation]);

  if (!activeDataset) {
    return (
      <EmptyDatasetState
        accent="purple"
        icon={<Users className="w-7 h-7" />}
        badge="Track B · K-Means RFM Clustering"
        title="Customer Segmentation Needs Transaction Data"
        description="Activate a dataset containing customer IDs, order dates, and revenue to partition accounts via Recency, Frequency & Monetary (RFM) K-Means clustering."
        sampleChips={["VIP Champions", "Loyal Customers", "Potential Loyalists", "At-Risk", "Lost Accounts"]}
        highlights={[
          { title: "Automated RFM Scoring", detail: "Aggregates Recency, Frequency, and Monetary totals per customer automatically." },
          { title: "Standardized K-Means (k=5)", detail: "Scales behavioral features cleanly before grouping buyers into 5 clear cohorts." },
          { title: "Pareto Revenue Visibility", detail: "Spot the top VIP share driving disproportionate revenue & retention value." },
        ]}
        onLoadDemo={loadDemoDataset}
      />
    );
  }
  if (loading && !data) {
    return (
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        {Array.from({ length: 3 }).map((_, i) => <CardSkeleton key={i} />)}
      </div>
    );
  }
  if (error) return <ErrorState message={error} onRetry={runSegmentation} />;
  if (!data) return null;

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold tracking-tight flex items-center gap-2">
          <Users className="w-6 h-6 text-indigo-600" /> RFM Customer Segmentation
        </h1>
        <p className="text-sm text-slate-500 dark:text-slate-400">
          K-Means clustering across Recency, Frequency, and Monetary value ({data.total_customers.toLocaleString()} customers).
        </p>
      </div>

      {/* Segment Cards */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-5 gap-4">
        {data.segments.map((seg) => (
          <div key={seg.segment} className="rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-navy-900 p-4 shadow-card">
            <div className="flex items-center justify-between mb-2">
              <span
                className="w-2.5 h-2.5 rounded-full"
                style={{ backgroundColor: SEGMENT_COLORS[seg.segment] || "#6366F1" }}
              />
              <span className="text-xs font-semibold text-slate-500">{seg.percentage}%</span>
            </div>
            <h3 className="text-sm font-bold text-slate-900 dark:text-white">{seg.segment}</h3>
            <p className="text-xl font-extrabold tabular-nums mt-1">{seg.customer_count}</p>
            <p className="text-xs text-slate-500 mt-1">Avg Order: {formatCurrency(seg.avg_purchase_value)}</p>
            <p className="text-[11px] text-slate-400 mt-2 line-clamp-2">{seg.insight}</p>
          </div>
        ))}
      </div>

      {/* Charts */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-navy-900 p-5 shadow-card">
          <h3 className="text-base font-semibold mb-1">Revenue by Customer Segment</h3>
          <p className="text-xs text-slate-500 mb-4">Total spend contribution per K-Means cohort</p>
          <div className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={data.segments}>
                <CartesianGrid strokeDasharray="3 3" stroke="#E2E8F0" opacity={0.4} />
                <XAxis dataKey="segment" tick={{ fontSize: 11, fill: "#94A3B8" }} />
                <YAxis tick={{ fontSize: 11, fill: "#94A3B8" }} tickFormatter={(v) => formatCompactCurrency(v)} />
                <Tooltip formatter={(val: number) => formatCurrency(val)} />
                <Bar dataKey="total_revenue" radius={[6, 6, 0, 0]} name="Total Revenue">
                  {data.segments.map((s) => (
                    <Cell key={s.segment} fill={SEGMENT_COLORS[s.segment] || "#6366F1"} />
                  ))}
                </Bar>
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>

        <div className="rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-navy-900 p-5 shadow-card">
          <h3 className="text-base font-semibold mb-1">Frequency vs. Monetary Value</h3>
          <p className="text-xs text-slate-500 mb-4">Customer distribution by order frequency and total spend</p>
          <div className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <ScatterChart>
                <CartesianGrid strokeDasharray="3 3" stroke="#E2E8F0" opacity={0.4} />
                <XAxis type="number" dataKey="frequency" name="Orders" tick={{ fontSize: 11, fill: "#94A3B8" }} />
                <YAxis type="number" dataKey="monetary" name="Total Spend" tick={{ fontSize: 11, fill: "#94A3B8" }} tickFormatter={(v) => formatCompactCurrency(v)} />
                <ZAxis range={[40, 120]} />
                <Tooltip cursor={{ strokeDasharray: "3 3" }} />
                <Legend />
                {data.segments.map((seg) => (
                  <Scatter
                    key={seg.segment}
                    name={seg.segment}
                    data={data.customer_points.filter((p) => p.segment === seg.segment)}
                    fill={SEGMENT_COLORS[seg.segment] || "#6366F1"}
                  />
                ))}
              </ScatterChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>

      {data.insights.length > 0 && (
        <div className="rounded-2xl border border-indigo-200 dark:border-indigo-900/50 bg-indigo-50/50 dark:bg-indigo-950/20 p-5 space-y-2">
          <h3 className="text-sm font-semibold text-indigo-900 dark:text-indigo-200">Segment Behavior Insights</h3>
          {data.insights.map((ins, i) => (
            <p key={i} className="text-sm text-indigo-800 dark:text-indigo-300">• {ins}</p>
          ))}
        </div>
      )}
    </div>
  );
}
