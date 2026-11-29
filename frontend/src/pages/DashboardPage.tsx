import React, { useCallback, useEffect, useState } from "react";
import { ArrowDownRight, ArrowUpRight, Filter, Minus, RefreshCw } from "lucide-react";
import {
  Area, AreaChart, Bar, BarChart, CartesianGrid, Cell, Legend, Line, LineChart,
  Pie, PieChart, ResponsiveContainer, Tooltip, XAxis, YAxis,
} from "recharts";
import { DashboardSkeleton, EmptyDatasetState, ErrorState } from "../components/ui/Common";
import { useDatasets } from "../hooks/useDataset";
import { useToast } from "../context/ToastContext";
import { api, getErrorMessage } from "../services/api";
import type { AnalyticsOverview } from "../types";
import { formatCompactCurrency, formatCurrency } from "../utils/formatters";

const COLORS = ["#4F46E5", "#2563EB", "#7C3AED", "#0EA5E9", "#10B981", "#F59E0B"];

export default function DashboardPage() {
  const { activeDataset, loadDemoDataset } = useDatasets();
  const { addToast } = useToast();

  const [overview, setOverview] = useState<AnalyticsOverview | null>(null);
  const [granularity, setGranularity] = useState<"daily" | "monthly" | "yearly">("daily");
  const [trendSeries, setTrendSeries] = useState<AnalyticsOverview["revenue_over_time"]>([]);
  const [category, setCategory] = useState("All");
  const [region, setRegion] = useState("All");
  const [startDate, setStartDate] = useState("");
  const [endDate, setEndDate] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [demoLoading, setDemoLoading] = useState(false);

  const fetchAnalytics = useCallback(async () => {
    if (!activeDataset) return;
    setLoading(true);
    setError(null);
    try {
      const params: Record<string, string> = {};
      if (startDate) params.start_date = startDate;
      if (endDate) params.end_date = endDate;
      if (category !== "All") params.category = category;
      if (region !== "All") params.region = region;

      const [ovRes, revRes] = await Promise.all([
        api.get<AnalyticsOverview>(`/analytics/${activeDataset.id}/overview`, { params }),
        api.get<{ series: AnalyticsOverview["revenue_over_time"] }>(`/analytics/${activeDataset.id}/revenue`, {
          params: { ...params, granularity },
        }),
      ]);
      setOverview(ovRes.data);
      setTrendSeries(revRes.data.series);
    } catch (err) {
      setError(getErrorMessage(err));
    } finally {
      setLoading(false);
    }
  }, [activeDataset, startDate, endDate, category, region, granularity]);

  useEffect(() => {
    setCategory("All");
    setRegion("All");
    setStartDate("");
    setEndDate("");
  }, [activeDataset?.id]);

  useEffect(() => {
    fetchAnalytics();
  }, [fetchAnalytics]);

  const handleDemo = async () => {
    setDemoLoading(true);
    try {
      await loadDemoDataset();
      addToast("Demo dataset loaded and analyzed!", "success");
    } catch (err) {
      addToast(getErrorMessage(err), "error");
    } finally {
      setDemoLoading(false);
    }
  };

  if (!activeDataset) {
    return <EmptyDatasetState onLoadDemo={handleDemo} loadingDemo={demoLoading} />;
  }

  if (loading && !overview) return <DashboardSkeleton />;
  if (error && !overview) return <ErrorState message={error} onRetry={fetchAnalytics} />;
  if (!overview) return null;

  const kpiKeys = ["total_revenue", "total_sales", "total_profit", "total_orders", "average_order_value", "total_customers"];

  return (
    <div className="space-y-6">
      {/* Header & Filters */}
      <div className="flex flex-col lg:flex-row lg:items-center lg:justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold tracking-tight text-slate-900 dark:text-white">Executive Analytics</h1>
          <p className="text-sm text-slate-500 dark:text-slate-400">
            Live metrics for <span className="font-medium text-slate-700 dark:text-slate-200">{activeDataset.name}</span>
            {overview.date_range.min_date && ` (${overview.date_range.min_date} to ${overview.date_range.max_date})`}
          </p>
        </div>

        <div className="flex flex-wrap items-center gap-2.5">
          <div className="inline-flex items-center gap-1.5 text-xs text-slate-500 mr-1">
            <Filter className="w-3.5 h-3.5" /> Filters:
          </div>
          <input
            type="date"
            value={startDate}
            onChange={(e) => setStartDate(e.target.value)}
            className="rounded-xl border border-slate-200 dark:border-slate-700 bg-white dark:bg-navy-900 px-2.5 py-1.5 text-xs"
            aria-label="Start date"
          />
          <input
            type="date"
            value={endDate}
            onChange={(e) => setEndDate(e.target.value)}
            className="rounded-xl border border-slate-200 dark:border-slate-700 bg-white dark:bg-navy-900 px-2.5 py-1.5 text-xs"
            aria-label="End date"
          />
          {overview.filters.categories.length > 0 && (
            <select
              value={category}
              onChange={(e) => setCategory(e.target.value)}
              className="rounded-xl border border-slate-200 dark:border-slate-700 bg-white dark:bg-navy-900 px-3 py-1.5 text-xs font-medium"
            >
              <option value="All">All Categories</option>
              {overview.filters.categories.map((c) => (
                <option key={c} value={c}>{c}</option>
              ))}
            </select>
          )}
          {overview.filters.regions.length > 0 && (
            <select
              value={region}
              onChange={(e) => setRegion(e.target.value)}
              className="rounded-xl border border-slate-200 dark:border-slate-700 bg-white dark:bg-navy-900 px-3 py-1.5 text-xs font-medium"
            >
              <option value="All">All Regions</option>
              {overview.filters.regions.map((r) => (
                <option key={r} value={r}>{r}</option>
              ))}
            </select>
          )}
          <button
            onClick={fetchAnalytics}
            className="inline-flex items-center gap-1.5 rounded-xl border border-slate-200 dark:border-slate-700 bg-white dark:bg-navy-900 hover:bg-slate-50 dark:hover:bg-navy-800 px-3 py-1.5 text-xs font-medium"
          >
            <RefreshCw className={`w-3.5 h-3.5 ${loading ? "animate-spin" : ""}`} />
            Refresh
          </button>
        </div>
      </div>

      {/* KPI Cards */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-6 gap-4">
        {kpiKeys.map((key) => {
          const item = overview.kpis[key];
          if (!item) return null;
          const isUp = item.trend === "up";
          const isDown = item.trend === "down";
          return (
            <div key={key} className="rounded-2xl border border-slate-200/80 dark:border-slate-800 bg-white dark:bg-navy-900 p-4 shadow-card">
              <p className="text-xs font-medium text-slate-500 dark:text-slate-400 truncate">{item.label}</p>
              <p className="text-xl font-bold tracking-tight text-slate-900 dark:text-white tabular-nums mt-1.5">
                {item.formatted_value}
              </p>
              <div className="mt-2 flex items-center gap-1.5 text-xs">
                {item.change_percent !== null && item.change_percent !== undefined ? (
                  <span
                    className={`inline-flex items-center gap-0.5 font-semibold px-1.5 py-0.5 rounded-md ${
                      isUp
                        ? "bg-emerald-50 text-emerald-700 dark:bg-emerald-950/60 dark:text-emerald-300"
                        : isDown
                        ? "bg-rose-50 text-rose-700 dark:bg-rose-950/60 dark:text-rose-300"
                        : "bg-slate-100 text-slate-600 dark:bg-navy-800 dark:text-slate-300"
                    }`}
                  >
                    {isUp ? <ArrowUpRight className="w-3 h-3" /> : isDown ? <ArrowDownRight className="w-3 h-3" /> : <Minus className="w-3 h-3" />}
                    {item.change_percent > 0 ? `+${item.change_percent}%` : `${item.change_percent}%`}
                  </span>
                ) : (
                  <span className="text-slate-400">Baseline</span>
                )}
                <span className="text-[11px] text-slate-400">vs prior</span>
              </div>
            </div>
          );
        })}
      </div>

      {/* Revenue & Profit Over Time + Sales Over Time */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="rounded-2xl border border-slate-200/80 dark:border-slate-800 bg-white dark:bg-navy-900 p-5 shadow-card">
          <div className="flex items-center justify-between mb-4">
            <div>
              <h3 className="text-base font-semibold">Revenue & Profit Trends</h3>
              <p className="text-xs text-slate-500 dark:text-slate-400">Avg Profit Margin: {overview.profit_margin_avg}%</p>
            </div>
            <div className="inline-flex rounded-xl bg-slate-100 dark:bg-navy-800 p-0.5 text-xs font-medium">
              {(["daily", "monthly", "yearly"] as const).map((g) => (
                <button
                  key={g}
                  onClick={() => setGranularity(g)}
                  className={`px-2.5 py-1 rounded-lg capitalize transition-colors ${
                    granularity === g ? "bg-white dark:bg-navy-700 shadow-xs text-indigo-600 dark:text-indigo-300" : "text-slate-500"
                  }`}
                >
                  {g}
                </button>
              ))}
            </div>
          </div>
          <div className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <AreaChart data={trendSeries}>
                <defs>
                  <linearGradient id="revGrad" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor="#4F46E5" stopOpacity={0.25} />
                    <stop offset="95%" stopColor="#4F46E5" stopOpacity={0} />
                  </linearGradient>
                </defs>
                <CartesianGrid strokeDasharray="3 3" stroke="#E2E8F0" opacity={0.4} />
                <XAxis dataKey="date" tick={{ fontSize: 11, fill: "#94A3B8" }} minTickGap={24} />
                <YAxis tick={{ fontSize: 11, fill: "#94A3B8" }} tickFormatter={(v) => formatCompactCurrency(v)} />
                <Tooltip formatter={(val: number) => formatCurrency(val)} />
                <Legend />
                <Area type="monotone" dataKey="revenue" stroke="#4F46E5" strokeWidth={2} fill="url(#revGrad)" name="Revenue" />
                <Area type="monotone" dataKey="profit" stroke="#2563EB" strokeWidth={2} fill="none" name="Profit" />
              </AreaChart>
            </ResponsiveContainer>
          </div>
        </div>

        <div className="rounded-2xl border border-slate-200/80 dark:border-slate-800 bg-white dark:bg-navy-900 p-5 shadow-card">
          <div className="mb-4">
            <h3 className="text-base font-semibold">Sales Volume & Orders Over Time</h3>
            <p className="text-xs text-slate-500 dark:text-slate-400">Units sold ({overview.total_quantity_sold.toLocaleString()}) and order cadence</p>
          </div>
          <div className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={trendSeries}>
                <CartesianGrid strokeDasharray="3 3" stroke="#E2E8F0" opacity={0.4} />
                <XAxis dataKey="date" tick={{ fontSize: 11, fill: "#94A3B8" }} minTickGap={24} />
                <YAxis tick={{ fontSize: 11, fill: "#94A3B8" }} />
                <Tooltip />
                <Legend />
                <Line type="monotone" dataKey="sales" stroke="#7C3AED" strokeWidth={2} dot={false} name="Units Sold" />
                <Line type="monotone" dataKey="orders" stroke="#0EA5E9" strokeWidth={2} dot={false} name="Orders" />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>

      {/* Product & Category Breakdown */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="rounded-2xl border border-slate-200/80 dark:border-slate-800 bg-white dark:bg-navy-900 p-5 shadow-card">
          <h3 className="text-base font-semibold mb-1">Top-Performing Products</h3>
          <p className="text-xs text-slate-500 dark:text-slate-400 mb-4">Revenue and profit contribution by product</p>
          <div className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={overview.sales_by_product.slice(0, 7)} layout="vertical" margin={{ left: 20 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#E2E8F0" opacity={0.4} />
                <XAxis type="number" tick={{ fontSize: 11, fill: "#94A3B8" }} tickFormatter={(v) => formatCompactCurrency(v)} />
                <YAxis dataKey="name" type="category" width={130} tick={{ fontSize: 11, fill: "#94A3B8" }} />
                <Tooltip formatter={(val: number) => formatCurrency(val)} />
                <Legend />
                <Bar dataKey="revenue" fill="#4F46E5" radius={[0, 6, 6, 0]} name="Revenue" />
                <Bar dataKey="profit" fill="#2563EB" radius={[0, 6, 6, 0]} name="Profit" />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>

        <div className="rounded-2xl border border-slate-200/80 dark:border-slate-800 bg-white dark:bg-navy-900 p-5 shadow-card">
          <h3 className="text-base font-semibold mb-1">Sales by Category</h3>
          <p className="text-xs text-slate-500 dark:text-slate-400 mb-4">Revenue distribution across product categories</p>
          <div className="h-72">
            {overview.sales_by_category.length > 0 ? (
              <ResponsiveContainer width="100%" height="100%">
                <PieChart>
                  <Pie data={overview.sales_by_category} dataKey="revenue" nameKey="name" cx="50%" cy="50%" innerRadius={60} outerRadius={95} paddingAngle={3}>
                    {overview.sales_by_category.map((_, idx) => (
                      <Cell key={idx} fill={COLORS[idx % COLORS.length]} />
                    ))}
                  </Pie>
                  <Tooltip formatter={(val: number) => formatCurrency(val)} />
                  <Legend />
                </PieChart>
              </ResponsiveContainer>
            ) : (
              <div className="h-full flex items-center justify-center text-sm text-slate-400">No Category column mapped in dataset.</div>
            )}
          </div>
        </div>
      </div>

      {/* Regional & Customer Growth */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="rounded-2xl border border-slate-200/80 dark:border-slate-800 bg-white dark:bg-navy-900 p-5 shadow-card">
          <h3 className="text-base font-semibold mb-1">Sales by Region</h3>
          <p className="text-xs text-slate-500 dark:text-slate-400 mb-4">Geographic revenue breakdown</p>
          <div className="h-72">
            {overview.sales_by_region.length > 0 ? (
              <ResponsiveContainer width="100%" height="100%">
                <BarChart data={overview.sales_by_region}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#E2E8F0" opacity={0.4} />
                  <XAxis dataKey="name" tick={{ fontSize: 11, fill: "#94A3B8" }} />
                  <YAxis tick={{ fontSize: 11, fill: "#94A3B8" }} tickFormatter={(v) => formatCompactCurrency(v)} />
                  <Tooltip formatter={(val: number) => formatCurrency(val)} />
                  <Bar dataKey="revenue" fill="#6366F1" radius={[6, 6, 0, 0]} name="Revenue" />
                </BarChart>
              </ResponsiveContainer>
            ) : (
              <div className="h-full flex items-center justify-center text-sm text-slate-400">No Region column mapped in dataset.</div>
            )}
          </div>
        </div>

        <div className="rounded-2xl border border-slate-200/80 dark:border-slate-800 bg-white dark:bg-navy-900 p-5 shadow-card">
          <h3 className="text-base font-semibold mb-1">Customer Growth</h3>
          <p className="text-xs text-slate-500 dark:text-slate-400 mb-4">Monthly active vs. cumulative unique customers</p>
          <div className="h-72">
            {overview.customer_growth.length > 0 ? (
              <ResponsiveContainer width="100%" height="100%">
                <AreaChart data={overview.customer_growth}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#E2E8F0" opacity={0.4} />
                  <XAxis dataKey="month" tick={{ fontSize: 11, fill: "#94A3B8" }} />
                  <YAxis tick={{ fontSize: 11, fill: "#94A3B8" }} />
                  <Tooltip />
                  <Legend />
                  <Area type="monotone" dataKey="cumulative_customers" stroke="#4F46E5" fill="#4F46E5" fillOpacity={0.12} name="Cumulative Customers" />
                  <Area type="monotone" dataKey="active_customers" stroke="#10B981" fill="#10B981" fillOpacity={0.12} name="Monthly Active" />
                </AreaChart>
              </ResponsiveContainer>
            ) : (
              <div className="h-full flex items-center justify-center text-sm text-slate-400">Customer & Date columns required for growth tracking.</div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
