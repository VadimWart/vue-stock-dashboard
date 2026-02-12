# Vue Stock Dashboard Manager 📈

A modern, real-time stock tracking dashboard built with a **Vue 3** frontend and **FastAPI** backend. This application monitors the top 10 tech/market-cap companies, providing live updates on stock prices, daily changes, and historical trends via interactive sparkline charts.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Vue](https://img.shields.io/badge/Vue.js-3.x-4FC08D?logo=vue.js)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109+-009688?logo=fastapi)
![TailwindCSS](https://img.shields.io/badge/TailwindCSS-4.x-38B2AC?logo=tailwind-css)

## 🏗️ Tech Stack

### Frontend 🎨 (`/frontend`)
- **Framework:** [Vue 3](https://vuejs.org/) (Composition API, Script Setup)
- **Build Tool:** [Vite](https://vitejs.dev/)
- **Styling:** [Tailwind CSS 4](https://tailwindcss.com/)
- **Charts:** [ApexCharts](https://apexcharts.com/) (via `vue3-apexcharts`)
- **Icons:** [Lucide Vue](https://lucide.dev/)
- **Language:** TypeScript

### Backend 🐍 (`/backend`)
- **Framework:** [FastAPI](https://fastapi.tiangolo.com/)
- **Data Source:** [yfinance](https://pypi.org/project/yfinance/) (Yahoo Finance API)
- **Data Processing:** Pandas & NumPy
- **Server:** Uvicorn
- **Validation:** Pydantic

## ✨ Features

- **Live Stock Tracking:** Real-time data fetching for top market movers (AAPL, MSFT, GOOGL, AMZN, NVDA, etc.).
- **Interactive Visuals:** 
  - Dynamic **Sparkline Charts** showing 10-day price history.
  - Color-coded indicators for positive (Green) and negative (Red) trends.
- **Smart UI:**
  - Auto-fetched company logos via Google Favicons.
  - Responsive Grid Layout optimized for all device sizes.
  - Loading skeletons/animations for smoother UX.
- **Microservice Architecture:** Decoupled frontend and backend for easy scalability.

## 🚀 Getting Started

### Prerequisites
- **Node.js** (v20+)
- **Python** (v3.10+)

### 1. Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```
*Backend runs on: `http://localhost:8000`*

### 2. Frontend Setup
```bash
cd frontend
npm install
npm run dev
```
*Frontend runs on: `http://localhost:5173`*

### 3. One-Command Dev Start
The root `package.json` includes a script to run both simultaneously:
```bash
npm install # inside root folder
npm run dev
```

## 📂 Project Structure

```
vue-stock-dashboard/
├── backend/                # Python FastAPI Server
│   ├── main.py            # API Endpoints & Logic
│   └── requirements.txt    # Python Dependencies
├── frontend/               # Vue 3 Client Application
│   ├── src/
│   │   ├── components/    # Reusable UI (MetricCard, StockChart)
│   │   ├── views/         # Page Views (HomeView)
│   │   └── types/         # TypeScript Interfaces
│   └── package.json        # Frontend Dependencies
└── package.json            # Root scripts for concurrent execution
```

## 🔧 Implementation Details

- **Data Flow:** The frontend fetches `GET /api/metrics` on mount.
- **Backend Logic:** 
  - `yfinance` performs a bulk download for optimized performance.
  - Data is processed with Pandas to calculate daily change percentage and absolute value.
  - Pydantic models ensure type-safe API responses.
- **Chart Rendering:** `MetricChart.vue` uses `ApexCharts` in sparkline mode with minimized options (no grid, no axes) for a clean look.
