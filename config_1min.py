"""
Configuration for 1-Minute Fast Trading Bot
Update these settings before running
"""

# Zerodha API Credentials - UPDATE THESE! 
API_KEY = "your_api_key_here"
ACCESS_TOKEN = "your_access_token_here"
USER_ID = "your_user_id_here"

# Trading Parameters
INITIAL_CAPITAL = 10000  # ₹10,000
TARGET_PROFIT_PCT = 0.02  # 2% target profit (smaller for fast trading)
STOP_LOSS_PCT = -0.02  # -2% stop loss (tighter for fast trading)
MAX_POSITION_HOLD_DAYS = 1  # Hold max 1 day

# Position Sizing
RISK_PER_TRADE = 0.01  # Risk 1% per trade (more conservative for 1-min)
MAX_CONCURRENT_POSITIONS = 5  # Max 5 open positions (more aggressive)

# 1-MINUTE TRADING LOOP SETTINGS
CHECK_INTERVAL_SECONDS = 60  # Check signals every 60 seconds (1 minute)
DATA_INTERVAL = 'minute'  # Use 1-minute candles
LOOKBACK_DAYS = 2  # Look back 2 days of data
NUM_STOCKS_TO_SELECT = 8  # Trade only best 8 stocks (fewer for fast trading)

# INDICATORS FOR 1-MINUTE (SHORTER PERIODS)
SMA_SHORT = 6  # Fast MA (was 20)
SMA_LONG = 20  # Slow MA (was 50)
RSI_PERIOD = 7  # RSI period (was 14)
BOLLINGER_PERIOD = 10  # BB period (was 20)

# Top 50 Indian Companies by Market Cap
TOP_50_INDIAN_STOCKS = {
    'RELIANCE':  {'sector': 'Energy', 'market_cap_rank': 1},
    'TCS': {'sector': 'IT', 'market_cap_rank': 2},
    'HDFCBANK': {'sector': 'Banking', 'market_cap_rank': 3},
    'INFY': {'sector': 'IT', 'market_cap_rank': 4},
    'ICICIBANK': {'sector': 'Banking', 'market_cap_rank': 5},
    'HDFC': {'sector': 'Financial Services', 'market_cap_rank': 6},
    'WIPRO': {'sector': 'IT', 'market_cap_rank': 7},
    'JSWSTEEL': {'sector': 'Steel', 'market_cap_rank':  8},
    'AXISBANK': {'sector': 'Banking', 'market_cap_rank': 9},
    'BHARTIARTL': {'sector': 'Telecom', 'market_cap_rank': 10},
    'MARUTI': {'sector': 'Automotive', 'market_cap_rank': 11},
    'SUNPHARMA': {'sector': 'Pharma', 'market_cap_rank': 12},
    'LT':  {'sector': 'Engineering', 'market_cap_rank': 13},
    'BAJAJFINSV': {'sector': 'Financial Services', 'market_cap_rank': 14},
    'LTIM': {'sector': 'IT', 'market_cap_rank': 15},
    'SBIN': {'sector': 'Banking', 'market_cap_rank': 16},
    'DMART': {'sector': 'Retail', 'market_cap_rank': 17},
    'NESTLEIND': {'sector': 'FMCG', 'market_cap_rank': 18},
    'TECHM': {'sector': 'IT', 'market_cap_rank': 19},
    'KOTAKBANK': {'sector': 'Banking', 'market_cap_rank':  20},
    'ITC': {'sector': 'FMCG', 'market_cap_rank': 21},
    'POWERGRID': {'sector': 'Power', 'market_cap_rank': 22},
    'HCLTECH': {'sector': 'IT', 'market_cap_rank': 23},
    'HEROMOTOCORP': {'sector': 'Automotive', 'market_cap_rank': 24},
    'BAJAJ-AUTO': {'sector': 'Automotive', 'market_cap_rank': 25},
    'ULTRACEMCO': {'sector': 'Cement', 'market_cap_rank': 26},
    'ASIANPAINT': {'sector': 'Paint', 'market_cap_rank':  27},
    'ADANIGREEN': {'sector': 'Energy', 'market_cap_rank': 28},
    'SHRIRAMFIN': {'sector': 'Financial Services', 'market_cap_rank': 29},
    'INDIGO': {'sector': 'Aviation', 'market_cap_rank': 30},
    'ADANIENT': {'sector': 'Energy', 'market_cap_rank': 31},
    'HINDALCO': {'sector': 'Metal', 'market_cap_rank': 32},
    'NTPC': {'sector': 'Power', 'market_cap_rank': 33},
    'ZOMATO': {'sector': 'Food Delivery', 'market_cap_rank': 34},
    'COLPAL': {'sector': 'FMCG', 'market_cap_rank': 35},
    'PHARMEASY': {'sector': 'Healthcare', 'market_cap_rank': 36},
    'BRITANNIA': {'sector': 'FMCG', 'market_cap_rank': 37},
    'SIEMENS': {'sector': 'Electrical Equipment', 'market_cap_rank': 38},
    'BAJAJHLDNG': {'sector': 'Financial Services', 'market_cap_rank': 39},
    'EICHERMOT': {'sector': 'Automotive', 'market_cap_rank': 40},
    'GAIL': {'sector': 'Energy', 'market_cap_rank': 41},
    'M&M': {'sector': 'Automotive', 'market_cap_rank': 42},
    'ONGC': {'sector': 'Energy', 'market_cap_rank':  43},
    'TATAMOTORS': {'sector': 'Automotive', 'market_cap_rank': 44},
    'TATASTEEL': {'sector': 'Steel', 'market_cap_rank': 45},
    'CIPLA': {'sector': 'Pharma', 'market_cap_rank': 46},
    'ABCAPITAL': {'sector': 'Financial Services', 'market_cap_rank': 47},
    'IOC': {'sector': 'Energy', 'market_cap_rank': 48},
    'GODREJCP': {'sector': 'FMCG', 'market_cap_rank': 49},
    'BALKRISHNA': {'sector': 'Tyres', 'market_cap_rank': 50},
}