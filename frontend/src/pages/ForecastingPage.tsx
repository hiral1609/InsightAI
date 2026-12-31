import React, { useCallback, useEffect, useState } from "react";
import { AlertTriangle, Info, TrendingUp } from "lucide-react";
import {
  Area, CartesianGrid, ComposedChart, Legend, Line, ResponsiveContainer, Tooltip, XAxis, YAxis,
} from "recharts";
import { CardSkeleton, EmptyDatasetState, ErrorState } from "../components/ui/Common";
import { useDatasets } from "../hooks/useDataset";
import { api, getErrorMessage } from "../services/api";
import type { ForecastResponse } from "../types";
import { formatCompactCurrency, formatCurrency } from "../utils/formatters";

const MODELS = [
  { id: "xgboost", label: "XGBoost Regressor" },
  { id: "random_forest", label: "Random Forest" },
  { id: "linear_regression", label: "Linear Regression" },
  { id: "moving_average", label: "Moving Average" },
];

export default function ForecastingPage() {
  const { activeDataset, loadDemoDataset } = useDatasets();
  const [horizon, setHorizon] = useState<7 | 30 | 90>(30);
  const [modelType, setModelType] = useState("xgboost");
  const [data, setData] = useState<ForecastResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const runForecast = useCallback(async () => {
    if (!activeDataset) return;
    setLoading(true);
    setError(null);
    try {
      const res = await api.post<ForecastResponse>(`/forecast/${activeDataset.id}`, {
        horizon_days: horizon,
        model_type: modelType,
      });
      setData(res.data);
    } catch (err) {
      setError(getErrorMessage(err));
    } finally {
      setLoading(false);
    }
  }, [activeDataset, horizon, modelType]);

  useEffect(() => {
    runForecast();
  }, [runForecast]);

  if (!activeDataset) {
    return (
      <EmptyDatasetState
        accent="emerald"
        icon={<TrendingUp className="w-7 h-7" />}
        badge="Track A · Predictive Time-Series Engine"
        title="Sales Forecasting Studio Needs a Dataset"
        description="Select an uploaded CSV/Excel sheet with a date and revenue column—or launch the demo workspace—to project future revenue horizons with confidence intervals."
        sampleChips={["7-Day Forecast", "30-Day Outlook", "90-Day Quarter", "XGBoost · RF · Linear · MA"]}
        highlights={[
          { title: "Multi-Model Competition", detail: "Compare XGBoost, Random Forest, Linear Regression & Moving Average side by side." },
          { title: "Verified Holdout Metrics", detail: "Automatic 80/20 chronological evaluation reporting MAE, RMSE & MAPE accuracy." },
          { title: "90% Prediction Bands", detail: "Visual upper and lower uncertainty cones plotted directly atop historical revenue." },
        ]}
        onLoadDemo={loadDemoDataset}
      />
    );
  }

  const chartData = data
    ? [
        ...data.historical.map((h) => ({ date: h.date, actual: h.actual })),
        ...data.forecast.map((f) => ({
          date: f.date,
          predicted: f.predicted,
          range: [f.lower_bound, f.upper_bound],
          lower_bound: f.lower_bound,
          upper_bound: f.upper_bound,
        })),
      ]
    : [];

  return (
    <div className="space-y-6">
      <div className="flex flex-col lg:flex-row lg:items-center lg:justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold tracking-tight flex items-center gap-2">
            <TrendingUp className="w-6 h-6 text-indigo-600" /> Sales Forecasting
          </h1>
          <p className="text-sm text-slate-500 dark:text-slate-400">
            Predict future sales trajectories with confidence intervals for {activeDataset.name}.
          </p>
        </div>

        <div className="flex flex-wrap items-center gap-3">
          <div className="inline-flex rounded-xl bg-white dark:bg-navy-900 border border-slate-200 dark:border-slate-700 p-1 text-xs font-semibold">
            {([7, 30, 90] as const).map((d) => (
              <button
                key={d}
                onClick={() => setHorizon(d)}
                className={`px-3 py-1.5 rounded-lg transition-colors ${
                  horizon === d ? "bg-indigo-600 text-white" : "text-slate-600 dark:text-slate-300"
                }`}
              >
                Next {d} Days
              </button>
            ))}
          </div>

          <select
            value={modelType}
            onChange={(e) => setModelType(e.target.value)}
            className="rounded-xl border border-slate-200 dark:border-slate-700 bg-white dark:bg-navy-900 px-3 py-2 text-xs font-semibold"
          >
            {MODELS.map((m) => (
              <option key={m.id} value={m.id}>{m.label}</option>
            ))}
          </select>
        </div>
      </div>

      {loading && !data ? (
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
          {Array.from({ length: 4 }).map((_, i) => <CardSkeleton key={i} />)}
        </div>
      ) : error ? (
        <ErrorState message={error} onRetry={runForecast} />
      ) : data ? (
        <>
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-navy-900 p-4 shadow-card">
              <p className="text-xs text-slate-500">Projected {horizon}-Day Revenue</p>
              <p className="text-xl font-bold tabular-nums mt-1">{formatCurrency(data.summary.projected_total_revenue)}</p>
              <p className="text-xs text-indigo-600 dark:text-indigo-400 mt-1">
                {data.summary.expected_change_percent >= 0 ? "+" : ""}
                {data.summary.expected_change_percent}% vs prior {horizon}d
              </p>
            </div>
            <div className="rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-navy-900 p-4 shadow-card">
              <p className="text-xs text-slate-500">Projected Daily Avg</p>
              <p className="text-xl font-bold tabular-nums mt-1">{formatCurrency(data.summary.projected_daily_avg)}</p>
              <p className="text-xs text-slate-400 mt-1">Historical avg: {formatCurrency(data.model_metrics.avg_daily_revenue)}</p>
            </div>
            <div className="rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-navy-900 p-4 shadow-card">
              <p className="text-xs text-slate-500">Model Error (MAE / RMSE)</p>
              <p className="text-xl font-bold tabular-nums mt-1">${data.model_metrics.mae.toLocaleString()}</p>
              <p className="text-xs text-slate-400 mt-1">RMSE: ${data.model_metrics.rmse.toLocaleString()}</p>
            </div>
            <div className="rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-navy-900 p-4 shadow-card">
              <p className="text-xs text-slate-500">Validation MAPE</p>
              <p className="text-xl font-bold tabular-nums mt-1">{data.model_metrics.mape_percent}%</p>
              <p className="text-xs text-slate-400 mt-1">{data.model_metrics.historical_days} historical days</p>
            </div>
          </div>

          <div className="rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-navy-900 p-5 shadow-card">
            <h3 className="text-base font-semibold mb-1">Historical vs. Predicted Sales ({data.horizon_days}-Day Horizon)</h3>
            <p className="text-xs text-slate-500 mb-4">Shaded bounds indicate estimated 90% prediction interval.</p>
            <div className="h-80">
              <ResponsiveContainer width="100%" height="100%">
                <ComposedChart data={chartData}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#E2E8F0" opacity={0.4} />
                  <XAxis dataKey="date" tick={{ fontSize: 11, fill: "#94A3B8" }} minTickGap={24} />
                  <YAxis tick={{ fontSize: 11, fill: "#94A3B8" }} tickFormatter={(v) => formatCompactCurrency(v)} />
                  <Tooltip formatter={(val: unknown) => (typeof val === "number" ? formatCurrency(val) : String(val))} />
                  <Legend />
                  <Area type="monotone" dataKey="upper_bound" stroke="none" fill="#6366F1" fillOpacity={0.14} name="Upper Bound" />
                  <Area type="monotone" dataKey="lower_bound" stroke="none" fill="#FFFFFF" fillOpacity={0} name="Lower Bound" />
                  <Line type="monotone" dataKey="actual" stroke="#4F46E5" strokeWidth={2.2} dot={false} name="Historical Sales" />
                  <Line type="monotone" dataKey="predicted" stroke="#0EA5E9" strokeWidth={2.4} strokeDasharray="5 4" dot={false} name="Predicted Sales" />
                </ComposedChart>
              </ResponsiveContainer>
            </div>
          </div>

          <div className="rounded-xl border border-amber-200 dark:border-amber-900/50 bg-amber-50/70 dark:bg-amber-950/20 p-4 flex items-start gap-3 text-xs text-amber-900 dark:text-amber-200">
            <Info className="w-4 h-4 shrink-0 mt-0.5 text-amber-600" />
            <p>{data.disclaimer}</p>
          </div>
        </>
      ) : null}
    </div>
  );
}
