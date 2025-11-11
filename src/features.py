"""
Feature engineering pipeline for customer support ticket data.
"""

import pandas as pd
import numpy as np
from typing import Tuple, List


class FeatureBuilder:
    """Builds features from raw customer support ticket data."""
    
    def __init__(self):
        self.numeric_features = []
        self.categorical_features = []
    
    def transform(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Transform raw ticket data into features suitable for clustering.
        
        Args:
            df: Raw dataframe with ticket data
            
        Returns:
            DataFrame with engineered features
        """
        df = df.copy()
        
        # Ensure date columns are datetime
        date_cols = ['created_at', 'resolved_at', 'updated_at']
        for col in date_cols:
            if col in df.columns:
                df[col] = pd.to_datetime(df[col], errors='coerce')
        
        # Time-based features
        if 'created_at' in df.columns and 'resolved_at' in df.columns:
            df['resolution_time_hours'] = (
                (df['resolved_at'] - df['created_at']).dt.total_seconds() / 3600
            ).fillna(df['resolution_time_hours'].median() if 'resolution_time_hours' in df.columns else 24)
        
        # Ticket volume per customer
        if 'customer_id' in df.columns:
            ticket_counts = df.groupby('customer_id').size().to_dict()
            df['customer_ticket_count'] = df['customer_id'].map(ticket_counts)
        
        # Categorical encoding
        if 'priority' in df.columns:
            priority_map = {'low': 1, 'medium': 2, 'high': 3, 'urgent': 4}
            df['priority_encoded'] = df['priority'].map(priority_map).fillna(2)
        
        if 'status' in df.columns:
            df['is_resolved'] = (df['status'] == 'resolved').astype(int)
        
        # Identify feature lists
        self._identify_features(df)
        
        return df
    
    def _identify_features(self, df: pd.DataFrame):
        """Identify numeric and categorical features."""
        self.numeric_features = [
            col for col in df.columns 
            if df[col].dtype in ['int64', 'float64']
        ]
        
        self.categorical_features = [
            col for col in df.columns 
            if df[col].dtype == 'object' and col not in ['customer_id', 'ticket_id']
        ]
    
    def feature_lists(self) -> Tuple[List[str], List[str]]:
        """Return lists of numeric and categorical features."""
        return self.numeric_features, self.categorical_features

