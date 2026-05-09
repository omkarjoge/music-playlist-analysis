"""
Data Cleaning Module
Clean and preprocess music playlist data
"""
import pandas as pd
import numpy as np


def clean_data(df):
    """
    Clean raw music playlist data
    
    Args:
        df (DataFrame): Raw data
        
    Returns:
        DataFrame: Cleaned data
    """
    df = df.copy()
    
    # Remove duplicates
    df = df.drop_duplicates()
    
    # Handle missing values
    df = df.dropna()
    
    # Convert data types if needed
    if 'release_date' in df.columns:
        df['release_date'] = pd.to_datetime(df['release_date'], errors='coerce')
    
    return df
