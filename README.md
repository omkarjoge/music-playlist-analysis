# Music Playlist Analysis

## Project Overview
This project analyzes music playlist data to extract insights about track characteristics, popularity trends, and user preferences.

## Project Structure

```
music-playlist-analysis/
├── data/
│   ├── raw/                          # Raw input data
│   │   └── Atlantic_United_States.csv
│   └── processed/                    # Processed and engineered data
│       ├── cleaned_data.csv
│       └── feature_engineered_data.csv
│
├── notebooks/                        # Jupyter notebooks for analysis
│   ├── 01_data_understanding.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_feature_engineering.ipynb
│   ├── 04_eda_analysis.ipynb
│   └── 05_kpi_analysis.ipynb
│
├── src/                              # Source code modules
│   ├── data_loader.py
│   ├── data_cleaning.py
│   ├── feature_engineering.py
│   ├── analysis.py
│   └── utils.py
│
├── dashboard/                        # Streamlit dashboard
│   └── app.py
│
├── reports/                          # Analysis reports and documentation
│   ├── figures/
│   ├── research_paper.docx
│   └── executive_summary.docx
│
├── requirements.txt                  # Python dependencies
├── README.md                         # This file
└── .gitignore
```

## Setup Instructions

1. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Project

### 1. Data Processing
Run the notebooks in order:
- `01_data_understanding.ipynb` - Explore the raw data
- `02_data_cleaning.ipynb` - Clean and preprocess data
- `03_feature_engineering.ipynb` - Create new features
- `04_eda_analysis.ipynb` - Perform exploratory analysis
- `05_kpi_analysis.ipynb` - Calculate KPIs

### 2. Launch Dashboard
```bash
streamlit run dashboard/app.py
```

## Key Features

- **Data Cleaning**: Handles missing values, duplicates, and data type conversions
- **Feature Engineering**: Creates meaningful features from raw data
- **EDA**: Comprehensive exploratory data analysis with visualizations
- **KPI Analysis**: Calculates key performance indicators
- **Interactive Dashboard**: Streamlit-based visualization interface

## Technologies Used

- **Python 3.9+**
- **Pandas**: Data manipulation
- **NumPy**: Numerical operations
- **Matplotlib & Seaborn**: Static visualizations
- **Plotly**: Interactive visualizations
- **Scikit-learn**: Machine learning utilities
- **Streamlit**: Web dashboard
- **Jupyter**: Interactive notebooks

## License

MIT License

## Author

Music Playlist Analysis Team
