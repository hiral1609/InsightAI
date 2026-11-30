# InsightAI – AI-Powered Business Intelligence Platform

**InsightAI** is a full-stack, production-style Business Intelligence (BI) and predictive analytics platform. Upload CSV or Excel sales datasets to automatically clean data, compute live KPIs, forecast future sales, segment customers via RFM clustering, detect anomalies, chat with **Ask InsightAI**, and export executive PDF reports.

---

## Live Deployment

- **Web Application (Vercel)**: https://insight-ai-opal-five.vercel.app
- **Backend API & Swagger Docs (Render)**: https://insightai-backend-xcbq.onrender.com/docs
- **Health Endpoint**: https://insightai-backend-xcbq.onrender.com/health

> **Quick Try**: Open the web app and click **Sign In → 1-Click Demo Workspace (No Setup Needed)** or **Explore Demo** to explore the 1,503-row retail & SaaS dataset. *(Render's free backend sleeps after 15 minutes of inactivity, so the initial request may take ~20–40 seconds to wake up.)*

---

## Screenshots

### Landing Page
![InsightAI Landing Page](docs/screenshots/landing-hero.jpg)

### Executive Analytics Dashboard
![InsightAI Executive Analytics Dashboard](docs/screenshots/executive-dashboard.jpg)

---

## Key Features

- **Automated Data Ingestion & Cleaning**: Drag-and-drop CSV, XLS, and XLSX upload (up to 50MB) with currency normalization, duplicate removal, missing-value handling, data quality scoring, intelligent column role detection, and manual schema mapping.
- **Interactive Analytics Dashboard**: Real-time KPI cards (Total Revenue, Total Sales, Total Profit, Total Orders, Average Order Value, Total Customers) with period-over-period % changes, plus interactive Recharts visualizations with date, category, region, and granularity filters.
- **Multi-Model Sales Forecasting**: Forecast 7, 30, or 90 days ahead using **XGBoost**, **Random Forest**, **Linear Regression**, or **Moving Average**, complete with MAE/RMSE/MAPE metrics and prediction intervals.
- **RFM Customer Segmentation**: K-Means clustering across Recency, Frequency, and Monetary value to group customers into *VIP*, *Loyal*, *Potential*, *At-Risk*, and *Lost* segments.
- **Anomaly Detection**: **Isolation Forest** (with statistical Z-score/IQR fallback) to detect unusual revenue drops or spikes with severity badges and explanations.
- **Grounded AI Insights & Ask InsightAI**: Computes verified statistics in Python before generating executive summaries and answering natural-language analytics questions via a safe query layer (configurable OpenAI / Anthropic / Gemini API, plus a built-in rule-based fallback engine that requires no API key).
- **Executive PDF Reports**: Downloadable multi-section PDF reports generated with ReportLab and Matplotlib charts.
- **Security & Multi-Tenancy**: Bcrypt password hashing, signed JWT authentication, role-based access (`admin` / `user`), dataset ownership isolation, file validation, CORS, and sliding-window API rate limiting.

---

## Architecture & Tech Stack

- **Frontend**: React 18, TypeScript, Vite, Tailwind CSS, Recharts, Axios, React Router, Lucide Icons
- **Backend**: FastAPI, Pydantic v2, SQLAlchemy 2.0, Alembic, ReportLab, Matplotlib
- **Database & Cache**: PostgreSQL 16 (SQLite supported for zero-setup local dev), Redis 7, Celery 5
- **ML & Data**: Pandas, NumPy, Scikit-learn, XGBoost, SciPy
- **Cloud & DevOps**: Docker, Docker Compose, GitHub Actions CI/CD, AWS S3 storage abstraction, AWS EC2 + Nginx + Let's Encrypt HTTPS guide

---

## Quick Start (Local Development)

### 1. Backend Setup

```bash
cd InsightAI/backend
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
# source .venv/bin/activate

pip install -r requirements.txt
```

Copy environment configuration (optional ? defaults to local SQLite and eager background tasks out of the box):

```bash
cp ../.env.example .env
```

Start the FastAPI server:

```bash
uvicorn app.main:app --reload --port 8000
```

API interactive docs: `http://localhost:8000/docs`

### 2. Frontend Setup

```bash
cd InsightAI/frontend
npm install
npm run dev
```

Open `http://localhost:5173` in your browser. Click **Explore Demo** or register an account and load the built-in 180-day `retail_sales_demo.csv` dataset (also available in `sample_data/retail_sales_demo.csv`).

---

## Running with Docker Compose (Production Stack)

Starts **PostgreSQL**, **Redis**, **FastAPI Backend**, **Celery Worker**, and **Nginx Frontend**:

```bash
cd InsightAI
cp .env.example .env
docker compose up -d --build
```

- Frontend: `http://localhost:3000`
- Backend API & Docs: `http://localhost:8000/docs`

---

## Testing

### Backend Tests (Pytest)

```bash
cd InsightAI/backend
pytest -v
```

### Frontend Tests & Production Build

```bash
cd InsightAI/frontend
npm test
npm run build
```

---

## AWS Production Deployment

See [deploy/aws-ec2-setup.md](deploy/aws-ec2-setup.md) for step-by-step instructions covering S3 bucket setup, EC2 provisioning, Docker Compose deployment, Nginx reverse proxy, and Certbot HTTPS configuration.

---

## Project Team

| Name | Enrollment No. |
| --- | --- |
| **Arham Mehta** | `0827IT231031` |
| **Divyanshu Patil** | `0827IT231044` |
| **Hariom Patidar** | `0827IT231049` |
| **Hiral Shah** | `0827IT231056` |
