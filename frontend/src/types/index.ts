export interface User {
  id: number;
  name: string;
  email: string;
  role: "admin" | "user" | string;
  company?: string | null;
  created_at: string;
}

export interface DatasetColumn {
  id: number;
  column_name: string;
  detected_type: string;
  detected_role?: string | null;
  missing_count: number;
  unique_count: number;
}

export interface QualityReport {
  raw_rows?: number;
  cleaned_rows?: number;
  column_count?: number;
  missing_values_total?: number;
  duplicate_rows_removed?: number;
  invalid_dates_removed?: number;
  completeness_score?: number;
  numerical_columns?: string[];
  categorical_columns?: string[];
  datetime_columns?: string[];
  detected_roles?: Record<string, string>;
  missing_by_column?: Record<string, number>;
}

export interface Dataset {
  id: number;
  user_id: number;
  name: string;
  original_filename: string;
  file_size: number;
  row_count: number;
  column_count: number;
  status: "Uploaded" | "Processing" | "Completed" | "Failed" | string;
  error_message?: string | null;
  quality_report?: QualityReport | null;
  is_demo: number;
  created_at: string;
  updated_at: string;
  columns: DatasetColumn[];
}

export interface DatasetPreview {
  dataset_id: number;
  columns: DatasetColumn[];
  preview_rows: Record<string, unknown>[];
  quality_report: QualityReport;
}

export interface KPIItem {
  label: string;
  value: number;
  formatted_value: string;
  change_percent?: number | null;
  trend: "up" | "down" | "neutral" | string;
}

export interface AnalyticsOverview {
  dataset_id: number;
  kpis: Record<string, KPIItem>;
  date_range: { min_date?: string | null; max_date?: string | null };
  filters: { categories: string[]; regions: string[] };
  revenue_over_time: Array<{
    date: string;
    revenue: number;
    profit: number;
    sales: number;
    orders: number;
  }>;
  sales_by_product: Array<{
    name: string;
    revenue: number;
    profit: number;
    quantity: number;
    orders: number;
    profit_margin: number;
  }>;
  sales_by_category: Array<{
    name: string;
    revenue: number;
    profit: number;
    share_percent: number;
  }>;
  sales_by_region: Array<{
    name: string;
    revenue: number;
    profit: number;
    share_percent: number;
  }>;
  customer_growth: Array<{
    month: string;
    active_customers: number;
    new_customers: number;
    cumulative_customers: number;
  }>;
  profit_margin_avg: number;
  total_quantity_sold: number;
  summary_stats: Record<string, unknown>;
}

export interface ForecastResponse {
  dataset_id: number;
  horizon_days: number;
  model_type: string;
  model_metrics: {
    mae: number;
    rmse: number;
    mape_percent: number;
    historical_days: number;
    avg_daily_revenue: number;
  };
  historical: Array<{ date: string; actual: number }>;
  forecast: Array<{
    date: string;
    predicted: number;
    lower_bound: number;
    upper_bound: number;
  }>;
  summary: {
    projected_total_revenue: number;
    projected_daily_avg: number;
    expected_change_percent: number;
  };
  disclaimer: string;
}

export interface CustomerSegment {
  segment: string;
  customer_count: number;
  percentage: number;
  total_revenue: number;
  avg_purchase_value: number;
  avg_monetary: number;
  avg_frequency: number;
  avg_recency_days: number;
  insight: string;
}

export interface SegmentationResponse {
  dataset_id: number;
  total_customers: number;
  segments: CustomerSegment[];
  customer_points: Array<{
    customer_id: string;
    recency: number;
    frequency: number;
    monetary: number;
    avg_order_value: number;
    segment: string;
  }>;
  insights: string[];
}

export interface AnomalyItem {
  severity: "High" | "Medium" | "Low" | string;
  date: string;
  metric: string;
  expected_value: number;
  actual_value: number;
  deviation_percent: number;
  explanation: string;
}

export interface AnomalyResponse {
  dataset_id: number;
  method_used: string;
  total_anomalies: number;
  anomalies: AnomalyItem[];
  timeline: Array<{
    date: string;
    actual: number;
    expected: number;
    is_anomaly: boolean;
  }>;
}

export interface InsightsResponse {
  dataset_id: number;
  provider: string;
  executive_summary: string;
  insights: Array<{
    category: string;
    severity: string;
    title: string;
    detail: string;
  }>;
  recommendations: string[];
  grounded_metrics: Record<string, unknown>;
}

export interface ChatResponse {
  dataset_id: number;
  question: string;
  answer: string;
  intent: string;
  data_points?: Array<Record<string, unknown>> | null;
  chart_type?: string | null;
  chart_title?: string | null;
  metrics_used: Record<string, unknown>;
}

export interface ReportItem {
  id: number;
  user_id: number;
  dataset_id: number;
  title: string;
  report_path: string;
  status: string;
  created_at: string;
}
