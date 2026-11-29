# InsightAI REST API Reference

Base URL (local): `http://127.0.0.1:8000`
Interactive OpenAPI docs: `/docs`

## Authentication
- `POST /api/auth/register` ? Register user (`name`, `email`, `password`, `company?`)
- `POST /api/auth/login` ? Authenticate and receive JWT `access_token`
- `GET /api/auth/me` ? Fetch current authenticated user profile
- `PATCH /api/auth/me` ? Update profile `name` or `company`
- `POST /api/auth/forgot-password` ? Dispatch password reset acknowledgment

## Datasets
- `POST /api/datasets/upload` ? Multipart upload (`file`: `.csv`, `.xls`, `.xlsx`; optional `name`)
- `POST /api/datasets/demo` ? Provision or load the 180-day retail & SaaS demo dataset
- `GET /api/datasets` ? List datasets owned by the authenticated user
- `GET /api/datasets/{id}` ? Retrieve dataset metadata and detected schema columns
- `GET /api/datasets/{id}/preview` ? Preview cleaned rows and data quality report
- `PATCH /api/datasets/{id}` ? Rename dataset or override `column_mappings`
- `POST /api/datasets/{id}/reanalyze` ? Trigger full dataset re-analysis
- `DELETE /api/datasets/{id}` ? Delete dataset and stored files

## Analytics
- `GET /api/analytics/{dataset_id}/overview` ? KPIs, trends, product/category/region/customer breakdowns (`start_date`, `end_date`, `category`, `region`)
- `GET /api/analytics/{dataset_id}/revenue` ? Time-series revenue/profit (`granularity`: `daily` | `monthly` | `yearly`)
- `GET /api/analytics/{dataset_id}/products` ? Top and bottom performing products
- `GET /api/analytics/{dataset_id}/customers` ? Top customers, purchase frequency, and growth
- `GET /api/analytics/{dataset_id}/regions` ? Regional revenue breakdown

## Machine Learning
- `POST /api/forecast/{dataset_id}` ? Sales forecasting (`horizon_days`: 7..90, `model_type`: `xgboost` | `random_forest` | `linear_regression` | `moving_average`)
- `POST /api/segmentation/{dataset_id}` ? K-Means RFM customer segmentation (`n_clusters?`: 2..6)
- `POST /api/anomalies/{dataset_id}` ? Isolation Forest / statistical anomaly detection (`contamination`: 0.01..0.25)

## AI Insights & Chat
- `POST /api/insights/{dataset_id}` ? Grounded executive summary, insights, and recommendations
- `POST /api/chat/{dataset_id}` ? Ask InsightAI safe analytics-query assistant (`question`)

## PDF Reports
- `POST /api/reports/{dataset_id}` ? Generate executive PDF report (`title?`)
- `GET /api/reports` ? List generated reports for current user
- `GET /api/reports/{id}/download` ? Stream PDF binary download
