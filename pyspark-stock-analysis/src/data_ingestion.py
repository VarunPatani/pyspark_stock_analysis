import yfinance as yf
import pandas as pd
import os

def download_stock_data(ticker, start_date, end_date):
    if not os.path.exists('../data/raw'):
        os.makedirs('../data/raw')
    data = yf.download(ticker, start=start_date, end=end_date)
    data.to_csv(os.path.join('../data/raw', f'{ticker}_data.csv'))