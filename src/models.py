import pandas as pd
import numpy as np
from statsmodels.tsa.seasonal import seasonal_decompose
from statsmodels.tsa.holtwinters import ExponentialSmoothing
from sklearn.metrics import mean_absolute_percentage_error
import plotly.graph_objects as go
from plotly.subplots import make_subplots

class Forecaster:
    def __init__(self, data: pd.Series):
        self.data = data
        self.model = None
        self.forecast_values = None
        self.decomposition = None

    def train_model(self, seasonal_periods=12, trend='add', seasonal='add'):
        """
        Trains Holt-Winters Exponential Smoothing model.
        """
        # Fit the model on the entire dataset for future forecasting
        self.model = ExponentialSmoothing(
            self.data,
            seasonal_periods=seasonal_periods,
            trend=trend,
            seasonal=seasonal,
            freq='MS'
        ).fit()
        return self.model

    def generate_forecast(self, steps=6):
        """
        Predicts future demand for 'steps' months.
        """
        if not self.model:
            raise ValueError("Model not trained! Call train_model() first.")
        
        self.forecast_values = self.model.forecast(steps)
        return self.forecast_values

    def plot_forecast_interactive(self):
        """
        Generates a professional Plotly chart for the UI.
        """
        fig = go.Figure()

        # Historical Data
        fig.add_trace(go.Scatter(
            x=self.data.index, y=self.data,
            mode='lines', name='Historical Demand',
            line=dict(color='blue')
        ))

        # Forecast Data
        if self.forecast_values is not None:
            fig.add_trace(go.Scatter(
                x=self.forecast_values.index, y=self.forecast_values,
                mode='lines+markers', name='Predicted Demand',
                line=dict(color='red', dash='dash')
            ))

        fig.update_layout(
            title="Demand Forecast (Actual vs Predicted)",
            xaxis_title="Date",
            yaxis_title="Units Sold",
            template="plotly_white",
            hovermode="x unified"
        )
        return fig

    def decompose_signal(self):
        """Returns the trend/seasonality components."""
        self.decomposition = seasonal_decompose(self.data, model='additive')
        
        # Create a subplot for the 3 components
        fig = make_subplots(rows=3, cols=1, subplot_titles=("Trend", "Seasonality", "Residuals"))
        
        fig.add_trace(go.Scatter(x=self.data.index, y=self.decomposition.trend, name="Trend"), row=1, col=1)
        fig.add_trace(go.Scatter(x=self.data.index, y=self.decomposition.seasonal, name="Seasonality"), row=2, col=1)
        fig.add_trace(go.Scatter(x=self.data.index, y=self.decomposition.resid, name="Residuals"), row=3, col=1)
        
        fig.update_layout(height=800, title_text="Time Series Decomposition")
        return fig