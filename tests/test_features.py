"""
Tests for feature engineering pipeline.
"""

import pandas as pd
import pytest
from src.features import FeatureBuilder


def test_feature_builder_initialization():
    """Test FeatureBuilder initializes correctly."""
    builder = FeatureBuilder()
    assert builder.numeric_features == []
    assert builder.categorical_features == []


def test_feature_transformation():
    """Test feature transformation on sample data."""
    # Create sample data
    data = {
        'customer_id': [1, 1, 2, 2, 3],
        'ticket_id': [101, 102, 201, 202, 301],
        'created_at': pd.date_range('2024-01-01', periods=5, freq='D'),
        'resolved_at': pd.date_range('2024-01-02', periods=5, freq='D'),
        'priority': ['low', 'high', 'medium', 'low', 'urgent'],
        'status': ['resolved', 'resolved', 'open', 'resolved', 'resolved']
    }
    df = pd.DataFrame(data)
    
    builder = FeatureBuilder()
    result = builder.transform(df)
    
    # Check that new features were created
    assert 'resolution_time_hours' in result.columns
    assert 'customer_ticket_count' in result.columns
    assert 'priority_encoded' in result.columns
    assert 'is_resolved' in result.columns


def test_feature_lists():
    """Test that feature lists are properly identified."""
    data = {
        'numeric_col': [1, 2, 3, 4, 5],
        'text_col': ['a', 'b', 'c', 'd', 'e']
    }
    df = pd.DataFrame(data)
    
    builder = FeatureBuilder()
    builder.transform(df)
    numeric, categorical = builder.feature_lists()
    
    assert 'numeric_col' in numeric
    assert 'text_col' in categorical

