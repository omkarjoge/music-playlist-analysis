"""
Feature Engineering Module
Create new features from existing data
"""
import pandas as pd
import numpy as np


def engineer_features(df):
    """
    Engineer new features from raw data
    
    Args:
        df (DataFrame): Cleaned data
        
    Returns:
        DataFrame: Data with engineered features
    """
    df = df.copy()
    
    # Example features
    if 'duration_ms' in df.columns:
        df['duration_minutes'] = df['duration_ms'] / 60000
    
    if 'popularity' in df.columns:
        df['popularity_category'] = pd.cut(df['popularity'], 
                                           bins=[0, 33, 66, 100], 
                                           labels=['Low', 'Medium', 'High'])
    
    return df
