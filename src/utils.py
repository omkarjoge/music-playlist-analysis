"""
Utility Functions
Helper functions for the project
"""
import pandas as pd
import numpy as np


def get_column_stats(df, column):
    """Get statistics for a column"""
    return {
        'mean': df[column].mean(),
        'median': df[column].median(),
        'std': df[column].std(),
        'min': df[column].min(),
        'max': df[column].max()
    }


def normalize_column(df, column):
    """Normalize a column between 0 and 1"""
    return (df[column] - df[column].min()) / (df[column].max() - df[column].min())
