# Project Title: PySpark Stock Analysis

## Project Overview
This project aims to analyze daily stock price movements for Apple Inc. (AAPL) using PySpark. The analysis includes calculating daily returns and a 10-day moving average of the stock prices over the last five years. The project utilizes the yfinance library to download stock data and PySpark for efficient data processing.

## Project Structure
```
pyspark-stock-analysis
├── data
│   └── raw
├── notebooks
│   └── stock_analysis.ipynb
├── src
│   ├── analysis.py
│   └── data_ingestion.py
├── requirements.txt
└── README.md
```

## Setup Instructions
1. **Create a Virtual Environment**:
   - Navigate to the project directory.
   - Create a virtual environment:
     ```
     python -m venv venv
     ```
   - Activate the virtual environment:
     - On Windows:
       ```
       venv\Scripts\activate
       ```
     - On macOS/Linux:
       ```
       source venv/bin/activate
       ```

2. **Install Required Packages**:
   - Install the dependencies listed in `requirements.txt`:
     ```
     pip install -r requirements.txt
     ```

## Project Goals
- Download the last 5 years of stock data for Apple Inc. (AAPL) using the yfinance library.
- Calculate daily returns and a 10-day moving average of the stock prices.
- Perform exploratory data analysis and visualize the results using Jupyter Notebook.

## Usage
1. **Data Ingestion**:
   - Run the `data_ingestion.py` script to download the stock data:
     ```python
     from src.data_ingestion import download_stock_data
     download_stock_data('AAPL', '2018-01-01', '2023-01-01')
     ```

2. **Data Analysis**:
   - Use the `analysis.py` script to calculate daily returns and moving averages:
     ```python
     import pandas as pd
     from src.analysis import calculate_daily_returns, calculate_moving_average

     data = pd.read_csv('data/raw/AAPL_data.csv')
     data = calculate_daily_returns(data)
     data = calculate_moving_average(data)
     ```

3. **Exploratory Data Analysis**:
   - Open the `notebooks/stock_analysis.ipynb` Jupyter Notebook to visualize the results.

## Example Visualizations
- Daily Returns: A line chart showing the daily percentage change in stock prices.
- 10-Day Moving Average: A line chart overlaying the moving average on the stock's closing price.

## Conclusion
By following this project structure and instructions, you will gain hands-on experience with Hadoop and Spark concepts while analyzing stock price movements using PySpark.