import streamlit as st
import pandas as pd
import numpy as np
from src.processor import DataProcessor
from src.models import Forecaster

st.set_page_config(page_title="AI Demand & Inventory Planner", layout="wide")

st.title("🚀 Enterprise Demand & Inventory Planner")

# Sidebar
with st.sidebar:
    st.header("Settings")
    uploaded_file = st.file_uploader("Upload Sales Data (CSV)", type=['csv'])
    
    # Placeholder for Category Selector (filled after data load)
    category_placeholder = st.empty()
    
    forecast_horizon = st.slider("Forecast Months", 1, 24, 12)
    service_level = st.selectbox("Service Level Target", [0.90, 0.95, 0.99], index=1, 
                               help="Higher % = Less stockouts but more inventory cost.")

if uploaded_file is not None:
    # 1. Init & Load
    processor = DataProcessor()
    processor.load_data(uploaded_file)
    
    # 2. Category Selection
    categories = processor.get_categories()
    selected_cat = category_placeholder.selectbox("Select Category", categories)
    
    # 3. Process Data for Selection
    ts_data, avg_lead_time = processor.process_series(category=selected_cat)
    
    # Metric Cards
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Selected Segment", selected_cat)
    col2.metric("Avg Lead Time", f"{avg_lead_time:.1f} Days")
    col3.metric("Current Monthly Demand", f"{ts_data.iloc[-1]:,.0f}")
    
    # 4. Modeling
    forecaster = Forecaster(ts_data)
    model = forecaster.train_model()
    future_preds = forecaster.generate_forecast(steps=forecast_horizon)
    
    # 5. Inventory Optimization Logic (The "Smart" Part)
    # Calculate RMSE (Forecast Error) on training data
    residuals = model.resid
    rmse = np.sqrt(np.mean(residuals**2))
    
    # Safety Stock Formula: Z-score * RMSE * sqrt(Lead Time in Months)
    z_score = {0.90: 1.28, 0.95: 1.65, 0.99: 2.33}[service_level]
    lead_time_months = avg_lead_time / 30.0
    
    safety_stock = z_score * rmse * np.sqrt(lead_time_months)
    reorder_point = (future_preds.mean()) * lead_time_months + safety_stock
    
    col4.metric("Recommended Safety Stock", f"{int(safety_stock)} Units", delta="Buffer Inventory")

    # 6. Visualization
    st.subheader("Demand Forecast")
    st.plotly_chart(forecaster.plot_forecast_interactive(), use_container_width=True)
    
    # 7. Inventory Table
    st.subheader("📋 Inventory Planning Grid")
    inv_df = pd.DataFrame({
        "Month": future_preds.index.strftime('%Y-%m'),
        "Predicted Demand": future_preds.values.astype(int),
        "Safety Stock Needed": int(safety_stock),
        "Total Stock Required (Reorder Point)": (future_preds.values + safety_stock).astype(int)
    })
    st.dataframe(inv_df, use_container_width=True)
    
else:
    st.info("Upload data to initialize the planning engine.")