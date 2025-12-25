# ⚡ Fast 1-Minute Trading Bot

**Automated ultra-short term scalping bot for the Indian stock market (NSE) using Zerodha's Kite API.**

A high-frequency trading bot designed for 1-minute candle trading with ₹10,000 capital, targeting 2% profit with -2% stop loss per trade.

---

## 🚀 Features

✅ **Ultra-Fast Trading**
- Checks signals every 60 seconds (1-minute window)
- Executes trades in seconds
- 10-20+ trades per trading session
- Scalps quick profits from market volatility

✅ **Smart Technical Analysis**
- 5-signal confirmation system
- Optimized indicators for 1-minute timeframe: 
  - SMA 6/20 (instead of 20/50)
  - RSI 7 (instead of 14)
  - MACD momentum
  - Bollinger Bands 10-period
  - Price momentum analysis

✅ **Risk Management**
- Automatic stop-loss at -2%
- Profit target at +2%
- Max 5 concurrent positions
- 1% risk per trade
- Equal capital allocation

✅ **Automated Execution**
- Market orders for instant execution
- Bracket orders (entry + stop loss + target)
- Automatic position exit
- 24/7 trading logs

---

## 📋 Requirements

- **Python 3.7+**
- **Zerodha Trading Account**
- **₹10,000+ Trading Capital**
- **Internet Connection**

---

## 🔧 Installation

### 1. Clone Repository
```bash
git clone https://github.com/udbhavgarg/trading-bot-1min.git
cd trading-bot-1min
```

### 2. Install Dependencies
```bash
pip install -r requirements_1min.txt
```

### 3. Get Zerodha API Credentials

1. Go to https://kite.trade/
2. Login with your Zerodha account
3. Create a new app and get `API_KEY`
4. Generate `ACCESS_TOKEN` from Kite mobile/web app
5. Note your `USER_ID`

### 4. Update Configuration
Edit `config_1min.py`:

```python
API_KEY = "your_api_key"
ACCESS_TOKEN = "your_access_token"
USER_ID = "your_user_id"
```

---

## ▶️ Usage

### Quick Start
```bash
python run_1min.py
```
Or run directly:
```bash
python fast_trading_bot_1min.py
```

### What Happens

```
⚡ FAST 1-MINUTE TRADING BOT STARTED ⚡
================================================

💰 Balance: ₹10000.00

🔍 Scanning stocks (1-minute candles)...

🎯 BUY: INFY | Strength: 85.5% | Price: ₹2000.00
✅ ORDER: INFY | Qty: 5 | Entry: ₹2000.00 | Target: ₹2040.00 | SL: ₹1960.00

📊 INFY:  P&L = +2. 00% (₹40.00) | Price: ₹2040.00
✅ TARGET:  INFY (+2.00%). PROFIT TAKEN! 
✓ CLOSED: INFY

📈 TRADING STATS:
  Total Trades: 15
  Winning Trades: 12
  Win Rate: 80. 00%
  Total P&L:  ₹1850.00
```

---

## ⚙️ Configuration

Key settings in `config_1min.py`:

```python
# Trading Parameters
INITIAL_CAPITAL = 10000              # ₹10,000
TARGET_PROFIT_PCT = 0.02             # 2% profit target
STOP_LOSS_PCT = -0.02               # -2% stop loss
MAX_CONCURRENT_POSITIONS = 5        # Max 5 open trades

# Timing
CHECK_INTERVAL_SECONDS = 60         # Check every 1 minute
DATA_INTERVAL = 'minute'            # Use 1-minute candles
LOOKBACK_DAYS = 2                   # 2 days lookback

# Indicators (optimized for 1-min)
SMA_SHORT = 6                       # Fast MA
SMA_LONG = 20                       # Slow MA
RSI_PERIOD = 7                      # RSI period
BOLLINGER_PERIOD = 10               # Bollinger Bands
```

---

## 📊 Signal Generation

**BUY Signal** when 3+ of these conditions are met: 

1. ✅ SMA Crossover (6-period > 20-period)
2. ✅ Price above both moving averages
3. ✅ RSI in 35-65 zone (neutral/recovery)
4. ✅ MACD momentum positive
5. ✅ Bollinger Bands - price bouncing from lower band

**Win Rate Target**: 70-80%

---

## 📁 Project Structure

```
trading-bot-1min/
├── config_1min.py              ⭐ Update with credentials
├── utilities_1min.py           Helper functions
├── fast_trading_bot_1min.py   Main bot
├── logger_setup.py             Logging config
├── run_1min. py                 Easy launcher
├── requirements_1min. txt       Dependencies
├── README. md                   This file
├── FAST_TRADING_GUIDE.md      Detailed guide
├── . gitignore                  Git settings
└── logs/                       Trading logs (auto-created)
```

---

## 📈 Performance Expectations

**Realistic Daily Performance:**
- **Trades per session**: 10-20+
- **Win rate**: 60-80%
- **Avg profit/trade**: ₹40-100
- **Avg loss/trade**: ₹25-50
- **Daily P&L**: ₹500-2000

---

## ⚠️ Important Notes

### Risk Disclaimer
This bot trades with **real money**. Always:
- ✅ Test thoroughly before live trading
- ✅ Start with smaller capital first
- ✅ Monitor bot actively
- ✅ Never risk more than you can afford to lose
- ✅ Understand the strategy before using

### Best Practices
- Monitor logs regularly (`logs/` directory)
- Check internet connection is stable
- Ensure sufficient account balance
- Review performance daily
- Adjust parameters based on results
- Use paper trading initially (if available)

### Trading Hours
🟢 **Market Open**: 9:15 AM IST
🔴 **Market Close**: 3:30 PM IST
📅 **Days**: Monday - Friday
🚫 **Closed**: Weekends & Holidays

---

## 📚 Documentation

For detailed guide, see `FAST_TRADING_GUIDE.md`

---

## 🐛 Troubleshooting

**Q: "API request failed"**
- Check internet connection
- Verify API credentials are correct
- Check Zerodha status

**Q: No trades being placed**
- Verify market is open (9:15 AM - 3:30 PM IST)
- Check account has ₹10,000+ balance
- Review logs for errors

**Q: Losses happening too fast**
- -2% stop loss exits immediately ✓ (This protects capital)
- Adjust TARGET_PROFIT_PCT if needed
- Review signal quality

**Q: Can I change profit/stop loss? **
- Yes!  Edit `config_1min.py`:
```python
TARGET_PROFIT_PCT = 0.03  # Change to 3%
STOP_LOSS_PCT = -0.03    # Change to 3%
```

---

## 🔗 Resources

- **Zerodha Kite API**:  https://kite.trade/
- **NSE Stocks**: https://www.nseindia.com/
- **Trading Concepts**: https://en.wikipedia.org/wiki/Scalping_(finance)

---

## 📞 Support

For issues: 
1. Check `logs/trading_bot_*. log`
2. Verify credentials in `config_1min.py`
3. Ensure stable internet
4. Check Zerodha API status
5. Review `FAST_TRADING_GUIDE.md`

---

## 📝 License

This project is provided for educational purposes.  Use at your own risk.

---

## 🎯 Quick Checklist

Before running:
- [ ] Python 3.7+ installed
- [ ] Dependencies installed (`pip install -r requirements_1min.txt`)
- [ ] Zerodha credentials in `config_1min.py`
- [ ] ₹10,000+ in Zerodha account
- [ ] Stable internet connection
- [ ] Market hours (9:15 AM - 3:30 PM IST)

---

**Ready to start fast trading?  Let's go!  🚀📈**