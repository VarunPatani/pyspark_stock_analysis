import pandas as pd

def calculate_daily_returns(data):
    data['Daily Return'] = data['Close'].pct_change()
    return data

def calculate_moving_average(data, window=10):
    data['10 Day MA'] = data['Close'].rolling(window=window).mean()
    return data