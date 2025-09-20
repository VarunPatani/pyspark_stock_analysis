# PySpark Stock Analysis Project

## Overview

This project demonstrates a comprehensive analysis of historical stock data using Apache Spark's Python API (PySpark). It showcases various data processing, cleaning, and analysis techniques on time-series financial data. The primary goal is to extract meaningful insights, calculate key financial metrics, and visualize the results.

The analysis is performed on Apple Inc. (AAPL) stock data from 2019 to 2024.

## Features & Analysis Performed

*   **Data Ingestion**: Fetches historical stock data using the `yfinance` library.
*   **Data Cleaning**: Handles data type inference, renames columns, and prepares the dataset for analysis.
*   **Time-Based Aggregations**: Performs weekly and monthly aggregations to calculate Open, High, Low, Close (OHLC), and total Volume.
*   **Return Calculation**: Computes daily and monthly percentage returns which is also used to identify the volatility of the stock.
*   **Technical Indicators**:
    *   **Simple Moving Averages (SMA)**: Calculates and plots 50-day and 200-day SMAs.
*   **Spark SQL Integration**: Demonstrates the use of Spark SQL to query DataFrames and perform aggregations.
*   **Data Visualization**: Uses `matplotlib` and `seaborn` to plot distributions, returns, and moving averages.

## Project Structure

```
pyspark-stock-analysis/
├── data/
│   └── raw/
│       └── AAPL_data.csv   # Raw data is stored here
├── notebooks/
│   └── AAPL001.ipynb       # Main Jupyter Notebook for analysis
├── src/
│   ├── data_ingestion.py   # Script to download stock data
│   └── analysis.py         # (Optional) Module for analysis functions
├── README.md               # This file
└── requirements.txt        # Python dependencies
```

## Prerequisites

Before running the project, ensure you have the following installed:
1.  **Java 17**: Required for Apache Spark.
2.  **Apache Spark**: Download and set up Spark on your system. Make sure `SPARK_HOME` and `PATH` environment variables are configured correctly.
3.  **Python 3.8+**

## Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone <your-repository-url>
    cd pyspark-stock-analysis
    ```

2.  **Install Python dependencies:**
    It is recommended to use a virtual environment.
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    pip install -r requirements.txt
    ```

## How to Run

The entire analysis is contained within the `notebooks/AAPL001.ipynb` Jupyter Notebook.

1.  **Start Jupyter Notebook:**
    ```bash
    jupyter notebook
    ```

2.  **Open and Run the Notebook:**
    *   Navigate to `notebooks/` and open `AAPL001.ipynb`.
    *   The notebook is designed to be run sequentially from top to bottom.
    *   The first time you run it, the `data_ingestion` script will be called to download the AAPL stock data and save it to `data/raw/AAPL_data.csv`. On subsequent runs, it will use the existing file.
    *   Execute each cell to see the data transformations, analyses, and visualizations.

## Key Technologies

*   **Apache Spark (PySpark)**: For large-scale, distributed data processing.
*   **Pandas**: For data manipulation and as an interface for plotting libraries.
*   **Matplotlib & Seaborn**: For data visualization.
*   **Jupyter Notebook**: As the interactive environment for analysis.