# 🚀 Enterprise Demand & Inventory Planner

A production-grade End-to-End Demand Forecasting and Inventory Optimization system. This application ingests raw sales data, cleans and resamples it into time-series formats, forecasts future demand using Holt-Winters Exponential Smoothing, and calculates optimal Safety Stock levels based on desired Service Levels.

## 🌟 Key Features

### 1. 🧠 Automated Data Pipeline (`src/processor.py`)
- **Smart Resampling**: Automatically converts irregular transactional data (daily/random) into clean Monthly Time Series.
- **Gap Filling**: Handles missing dates and null values intelligently to ensure statistical continuity.
- **Lead Time Calculation**: Auto-computes average delivery times per category to feed into the inventory logic.

### 2. 🔮 Advanced Forecasting (`src/models.py`)
- **Algorithm**: Holt-Winters Exponential Smoothing (Additive Trend + Additive Seasonality).
- **Decomposition**: visualizes Trend, Seasonality, and Residuals to explain *why* the forecast looks the way it does.
- **Interactive Plots**: Uses Plotly for zoomable, interactive forecast charts.

### 3. 📦 Inventory Optimization Engine
- **Dynamic Safety Stock**: Calculates buffer stock based on forecast error (RMSE) and Lead Time.
- **Service Level Targets**: Allows users to toggle between 90%, 95%, and 99% service levels (Z-score based).
- **Reorder Points**: Suggests exactly when and how much to reorder.

### 4. 📊 Interactive Dashboard (`app.py`)
- Built with **Streamlit** for rapid, user-friendly interaction.
- Supports **Category Slicing** (Forecast specific product lines vs. Global sales).
- Export results to CSV.

---

## 📂 Project Structure

```text
demand_forecaster/
│
├── app.py                  # Main Streamlit Dashboard application
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
├── data/
│   └── flipkard.csv        # Raw input data (or your own CSV)
└── src/
    ├── __init__.py         # Package initializer
    ├── processor.py        # ETL & Data Cleaning Logic
    └── models.py           # Forecasting & Statistical Engine