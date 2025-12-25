"""
Utility functions for the trading bot
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import time

def get_instrument_token(kite, symbol):
    """
    Get instrument token for a symbol
    
    Args:
        kite: KiteConnect instance
        symbol: Stock symbol (e.g., 'INFY')
        
    Returns:
        Instrument token or None
    """
    try:
        instruments = kite.instruments('NSE')
        for instrument in instruments:
            if instrument['tradingsymbol'] == symbol:
                return instrument['instrument_token']
        return None
    except Exception as e:
        print(f"Error getting instrument token for {symbol}: {e}")
        return None

def get_historical_data(kite, instrument_token, interval='15minute', days=30):
    """
    Fetch historical OHLC data
    
    Args:
        kite: KiteConnect instance
        instrument_token: Token of instrument
        interval:  Candle interval ('minute', '5minute', '15minute', 'hourly', 'daily')
        days: Number of days of history
        
    Returns:
        DataFrame with OHLC data or None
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
        return df
    except Exception as e: 
        print(f"Error fetching historical data: {e}")
        return None

def calculate_moving_averages(df, short_window=20, long_window=50):
    """Calculate SMA"""
    if df is None or len(df) < long_window:
        return df
    
    df['SMA_20'] = df['close']. rolling(window=short_window).mean()
    df['SMA_50'] = df['close']. rolling(window=long_window).mean()
    return df

def calculate_rsi(df, period=14):
    """Calculate RSI"""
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

def calculate_bollinger_bands(df, window=20):
    """Calculate Bollinger Bands"""
    if df is None or len(df) < window:
        return df
    
    df['BB_middle'] = df['close'].rolling(window=window).mean()
    df['BB_std'] = df['close'].rolling(window=window).std()
    df['BB_upper'] = df['BB_middle'] + (df['BB_std'] * 2)
    df['BB_lower'] = df['BB_middle'] - (df['BB_std'] * 2)
    return df

def calculate_volatility(df):
    """Calculate annualized volatility"""
    if df is None or len(df) < 2:
        return 0
    
    returns = df['close'].pct_change()
    volatility = returns.std() * np.sqrt(252)
    return volatility * 100

def calculate_momentum(df, period=5):
    """Calculate momentum (price change over N days)"""
    if df is None or len(df) < period:
        return 0
    
    price_change = ((df['close'].iloc[-1] - df['close'].iloc[-period]) / df['close'].iloc[-period]) * 100
    return price_change

def safe_sleep(seconds):
    """Sleep with keyboard interrupt handling"""
    try:
        time.sleep(seconds)
    except KeyboardInterrupt:
        print("\n⚠️  Trading bot interrupted by user")
        raise