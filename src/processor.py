import pandas as pd
import numpy as np

class DataProcessor:
    def __init__(self):
        self.data = None
        self.raw_df = None

    def load_data(self, file_path: str, date_col='listing_date'):
        """Loads and caches the raw dataframe."""
        self.raw_df = pd.read_csv(file_path)
        self.raw_df[date_col] = pd.to_datetime(self.raw_df[date_col], format='%d-%m-%Y', errors='coerce')
        self.raw_df = self.raw_df.dropna(subset=[date_col, 'units_sold'])
        return self.raw_df

    def get_categories(self):
        """Returns list of unique categories for the dropdown."""
        if self.raw_df is None: return []
        return ['All Categories'] + list(self.raw_df['category'].unique())

    def process_series(self, category='All Categories', target_col='units_sold'):
        """
        Aggregates data based on user selection (Global or Specific Category).
        Returns: Time Series (pd.Series) & Average Lead Time (float).
        """
        df = self.raw_df.copy()
        
        # Filter by Category if selected
        if category != 'All Categories':
            df = df[df['category'] == category]
            
        # Calculate Average Lead Time (Delivery Days) for Inventory Logic
        avg_lead_time = df['delivery_days'].mean() if 'delivery_days' in df.columns else 7

        # Aggregate to Monthly
        ts_data = (
            df.groupby('listing_date')[target_col]
            .sum()
            .resample('MS')
            .sum()
            .fillna(0)
        )
        return ts_data, avg_lead_time