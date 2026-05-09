"""
Data Loader Module
Load music playlist data from various sources
"""
import pandas as pd
from pathlib import Path


def load_csv(filepath):
    """Load CSV file"""
    return pd.read_csv(filepath)


def load_raw_data(filename):
    """Load raw data from data/raw/ directory"""
    data_path = Path(__file__).parent.parent / 'data' / 'raw' / filename
    return load_csv(data_path)


def load_processed_data(filename):
    """Load processed data from data/processed/ directory"""
    data_path = Path(__file__).parent.parent / 'data' / 'processed' / filename
    return load_csv(data_path)
