# Quick Setup Guide

## Prerequisites

- Python 3.7+ installed
- Zerodha trading account
- ₹10,000 trading capital
- Internet connection

## Step-by-Step Setup

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 2. Get API Credentials from Zerodha

a) Go to https://kite.trade/
b) Login with your Zerodha account
c) Create a new app
d) Get your `API_KEY`
e) In Kite app, go to Settings > API Tokens
f) Generate `ACCESS_TOKEN`
g) Copy your `USER_ID` from profile

### 3. Update config.py

```python
API_KEY = "your_api_key_from_step_2d"
ACCESS_TOKEN = "your_access_token_from_step_2f"
USER_ID = "your_user_id_from_step_2g"
```

### 4. Run Stock Selector

First time, select which stocks to trade:

```bash
python stock_selector.py
```

Wait for analysis to complete. You'll see: 

```
SMART STOCK SELECTOR - BEST STOCKS FOR TRADING
==================================================

Selected 12 stocks for trading with ₹10,000 capital

Rank  Symbol      Sector          Price       Volatility  RSI     Momentum  Score
---- ----------- --------------- ----------- ----------- ------- --------- ------
1    INFY        IT             2000. 00     3.45%       52.3    +2.15%    87.50
... 
```

### 5. Copy Selected Stocks

From the output, copy the symbol list: 

```
COPY THESE SYMBOLS TO YOUR TRADING BOT: 

[
    'INFY',
    'WIPRO',
    'TCS',
    ... 
]
```

Edit `trading_bot.py` and update: 

```python
SELECTED_STOCKS = [
    'INFY',
    'WIPRO',
    'TCS',
    'MARUTI',
    'HEROMOTOCORP',
    'SUNPHARMA',
    'ASIANPAINT',
    'TATASTEEL',
    'ADANIGREEN',
    'ZOMATO',
    'INDIGO',
    'EICHERMOT',
]
```

### 6. (Optional) Backtest Before Trading Live

```bash
python backtester.py
```

Review the performance metrics. 

### 7. Run the Trading Bot

```bash
python trading_bot.py
```

You'll see:

```
================================================================================
✓ TRADING BOT INITIALIZED
================================================================================
Capital: ₹10000
Selected stocks: 12
Capital per stock: ₹833.33
Max concurrent positions: 3
Target Profit: +5.0%
Stop Loss: -5.0%
================================================================================

🚀 OPTIMIZED TRADING BOT STARTED
================================================================================
Selected Stocks (12): INFY, WIPRO, TCS, MARUTI, HEROMOTOCORP, SUNPHARMA, ASIANPAINT, TATASTEEL, ADANIGREEN, ZOMATO, INDIGO, EICHERMOT
================================================================================


📍 CYCLE #1 - 2025-12-25 10:30:00
--------------------------------------------------------------------------------
💰 Available Balance: ₹10000.00

🔍 Scanning stocks for signals...
--------------------------------------------------------------------------------

⏱️  Waiting 15 minutes before next cycle...
```

## Monitoring

The bot will:
- Check for BUY signals every 15 minutes
- Place bracket orders when conditions are met
- Monitor open positions continuously
- Auto-exit at profit target or stop loss
- Log everything to `logs/` directory

## Stopping the Bot

Press `Ctrl+C` to stop gracefully.

## Troubleshooting

**Q: "Error getting instrument token"**
A: Make sure the stock symbol is correct.  Check NSE symbols. 

**Q: "API request failed"**
A: Check your internet connection and API credentials.

**Q: "Insufficient funds"**
A: Ensure you have ₹10,000+ in your Zerodha account.

**Q: No trades being placed**
A: Check if market is open (9:15 AM - 3:30 PM IST, Monday-Friday)

## Important Notes

✅ **Best Practices:**
- Start with paper trading first
- Monitor the bot regularly
- Check logs for any errors
- Keep computer running while bot is active
- Don't manually trade the same stocks

⚠️ **Risk Management:**
- Only risk money you can afford to lose
- Start with smaller capital if unsure
- Test on backtest before live trading
- Review strategy regularly
- Market conditions change

## Next Steps

1. ✓ Setup credentials
2. ✓ Run stock selector
3. ✓ Copy selected stocks
4. ✓ Backtest (optional)
5. ✓ Run trading bot
6. Monitor and learn

---

**Good luck with your trading!  📈**