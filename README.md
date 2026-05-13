# MarketPulse — Fintech Analytics Platform

A full-stack fintech analytics platform built with **React.js** and **Flask**, designed for tracking user engagement, funnel conversion, and key performance indicators in real time.

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)
![React](https://img.shields.io/badge/React-18+-61DAFB?logo=react&logoColor=black)
![Flask](https://img.shields.io/badge/Flask-2.3-000000?logo=flask&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

---

## Features

### 📊 DAU / WAU / MAU Tracking Dashboard
- Cohort-segmented SQL queries for daily, weekly, and monthly active user metrics.
- Interactive area charts powered by **Recharts** to visualize user engagement trends over time.

### 🔻 Drop-off Funnel Analysis
- Multi-step funnel view: **Registration → KYC → IPO Screener → Watchlist → Trade**.
- Surfaces the exact step with the highest churn (e.g., *23% drop-off at IPO Screener*).
- Horizontal bar chart with per-step drop-off percentages and a detailed churn breakdown table.

### 🔌 8 RESTful API Endpoints
| Endpoint | Description |
|---|---|
| `GET /api/metrics/dau` | Daily / Weekly / Monthly active users |
| `GET /api/metrics/funnel` | Funnel drop-off analysis |
| `GET /api/metrics/cohort` | Cohort retention data |
| `GET /api/metrics/retention` | Retention curve data |
| `GET /api/metrics/events` | Recent event log |
| `GET /api/kpi/summary` | Aggregate KPI tiles |
| `GET /api/kpi/trends` | Time-series KPI trends |
| `GET /api/health` | Pipeline health status |

All endpoints return structured JSON with clean error handling.

### 🧩 Self-Service KPI Cards
- Non-technical stakeholder view — no raw SQL, just labelled metric tiles.
- Auto-refreshed every **30 seconds** for real-time monitoring.

### ⚡ Performance
- Report generation completes in **under 30 seconds** end-to-end.
- Pandas-driven ETL with SQLAlchemy ORM for optimized query execution.

---

## Tech Stack

| Layer | Technology |
|---|---|
| **Frontend** | React 18, TypeScript, Vite, Recharts, Lucide Icons |
| **Backend** | Python 3.11+, Flask, Flask-CORS, SQLAlchemy |
| **ETL** | Pandas, SQL cohort segmentation module |
| **Database** | SQLite (dev) / MySQL (production) |
| **Styling** | Vanilla CSS with glassmorphic design system |

---

## Project Structure

```
Market Plus/
├── backend/
│   ├── app.py              # Flask application entry point
│   ├── models.py           # SQLAlchemy ORM models
│   ├── analytics.py        # Reusable cohort & funnel ETL module
│   ├── routes.py           # 8 RESTful API endpoints
│   ├── seed_data.py        # Realistic fintech data generator
│   └── requirements.txt    # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── Dashboard.tsx    # Main analytics dashboard
│   │   │   ├── FunnelChart.tsx  # Drop-off funnel visualization
│   │   │   └── MetricCard.tsx   # Self-service KPI card
│   │   ├── App.tsx
│   │   └── index.css           # Premium design system
│   ├── package.json
│   └── vite.config.ts
└── README.md
```

---

## Getting Started

### Prerequisites
- Python 3.11+
- Node.js 18+
- npm or yarn

### Backend Setup

```bash
cd backend
pip install -r requirements.txt
python seed_data.py    # Seed the database with demo data
python app.py          # Start Flask server on http://localhost:5000
```

### Frontend Setup

```bash
cd frontend
npm install
npm run dev            # Start Vite dev server on http://localhost:5173
```

### Switch to MySQL (Production)

Update the `DATABASE_URL` environment variable:

```
DATABASE_URL=mysql+pymysql://user:password@host:3306/marketpulse
```

---

## Screenshots

### KPI Dashboard
Premium glassmorphic dashboard with real-time DAU, trade volume, conversion rate, and total user metrics.

### Funnel Analysis
Visual drop-off analysis from Registration through Trade, highlighting the highest-churn step.

### Churn Breakdown Table
Detailed per-step churn data with progress indicators for quick stakeholder review.

---

## API Usage

```bash
# Health check
curl http://localhost:5000/api/health

# Get KPI summary
curl http://localhost:5000/api/kpi/summary

# Get funnel data
curl http://localhost:5000/api/metrics/funnel
```

**Sample Response** (`/api/kpi/summary`):
```json
{
  "status": "success",
  "data": {
    "total_users": 100,
    "total_trades": 42,
    "dau": 67,
    "conversion_rate": "12.5%"
  }
}
```

---

## License

This project is licensed under the MIT License.

---

## Developed by

**Akshat** — [github.com/akshat-spec](https://github.com/akshat-spec)
