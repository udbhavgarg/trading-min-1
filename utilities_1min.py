"""
Utility functions for 1-minute fast trading bot
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import time
from config_1min import SMA_SHORT, SMA_LONG, RSI_PERIOD, BOLLINGER_PERIOD

def get_instrument_token(kite, symbol):
    """Get instrument token for a symbol"""
    try:
        instruments = kite.instruments('NSE')
        for instrument in instruments:
            if instrument['tradingsymbol'] == symbol:
                return instrument['instrument_token']
        return None
    except Exception as e:
        print(f"Error getting token for {symbol}: {e}")
        return None

def get_historical_data(kite, instrument_token, interval='minute', days=2):
    """
    Fetch historical OHLC data
    For 1-minute trading, we use 'minute' interval and shorter lookback
    """
    try: 
        from_date = datetime.now() - timedelta(days=days)
        to_date = datetime.now()
        
        data = kite.historical_data(
            instrument_token=instrument_token,
            from_date=from_date,
            to_date=to_date,
            interval=interval
        )
        
        if not data: 
            return None
        
        df = pd.DataFrame(data)
        df['date'] = pd.to_datetime(df['date'])
        return df. sort_values('date').reset_index(drop=True)
    except Exception as e: 
        print(f"Error fetching data: {e}")
        return None

def calculate_moving_averages_fast(df, short_window=SMA_SHORT, long_window=SMA_LONG):
    """Calculate fast moving averages for 1-minute trading"""
    if df is None or len(df) < long_window:
        return df
    
    df['SMA_short'] = df['close'].rolling(window=short_window).mean()
    df['SMA_long'] = df['close']. rolling(window=long_window).mean()
    return df

def calculate_rsi_fast(df, period=RSI_PERIOD):
    """Calculate RSI with shorter period for 1-minute trading"""
    if df is None or len(df) < period:
        return df
    
    delta = df['close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
    
    rs = gain / loss
    df['RSI'] = 100 - (100 / (1 + rs))
    return df

def calculate_macd(df):
    """Calculate MACD"""
    if df is None or len(df) < 26:
        return df
    
    exp1 = df['close'].ewm(span=12, adjust=False).mean()
    exp2 = df['close'].ewm(span=26, adjust=False).mean()
    
    df['MACD'] = exp1 - exp2
    df['MACD_signal'] = df['MACD'].ewm(span=9, adjust=False).mean()
    df['MACD_histogram'] = df['MACD'] - df['MACD_signal']
    return df

def calculate_bollinger_bands_fast(df, window=BOLLINGER_PERIOD):
    """Calculate Bollinger Bands with faster period"""
    if df is None or len(df) < window:
        return df
    
    df['BB_middle'] = df['close'].rolling(window=window).mean()
    df['BB_std'] = df['close'].rolling(window=window).std()
    df['BB_upper'] = df['BB_middle'] + (df['BB_std'] * 2)
    df['BB_lower'] = df['BB_middle'] - (df['BB_std'] * 2)
    return df

def calculate_momentum_fast(df, period=3):
    """Calculate fast momentum (3-period instead of 5)"""
    if df is None or len(df) < period:
        return 0
    
    price_change = ((df['close']. iloc[-1] - df['close'].iloc[-period]) / df['close'].iloc[-period]) * 100
    return price_change

def calculate_volatility_fast(df):
    """Calculate volatility for 1-minute bars"""
    if df is None or len(df) < 5:
        return 0
    
    recent_df = df.tail(30)
    returns = recent_df['close'].pct_change()
    volatility = returns.std() * np.sqrt(252 * 390)
    return volatility * 100