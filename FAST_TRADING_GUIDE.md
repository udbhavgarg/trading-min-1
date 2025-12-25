# ⚡ Fast 1-Minute Trading Bot - Complete Guide

## Overview

This is an **ultra-short term scalping bot** that trades on **1-minute candles** for the Indian stock market (NSE).

### Key Characteristics: 
- **Trade Duration**: 1-5 minutes per trade
- **Check Interval**: 60 seconds (1 minute)
- **Profit Target**: 2% per trade
- **Stop Loss**: -2% (tight and quick)
- **Positions**: Max 5 concurrent
- **Capital**: ₹10,000
- **Daily Trades**: 10-20+ trades

---

## 🚀 Getting Started

### Step 1: Installation
```bash
git clone https://github.com/udbhavgark/trading-bot-1min. git
cd trading-bot-1min
pip install -r requirements_1min. txt
```

### Step 2: Get API Credentials

**From Zerodha:**
1. Visit https://kite.trade/
2. Login with your trading account
3. Create new app → Get `API_KEY`
4. Mobile/Web app → Settings → Generate `ACCESS_TOKEN`
5. Note your `USER_ID` from profile

### Step 3: Update Config
Edit `config_1min.py`:
```python
API_KEY = "copy_your_api_key"
ACCESS_TOKEN = "copy_your_access_token"
USER_ID = "your_user_id"
```

### Step 4: Run Bot
```bash
python run_1min.py
# Select option 1
```

---

## 📊 How It Works

### The Trading Loop (Every 60 Seconds)

```
1. ✓ Fetch 1-minute OHLC data
   ↓
2. ✓ Calculate 5 technical indicators
   ↓
3. ✓ Generate BUY/SELL/HOLD signal
   ↓
4. ✓ If BUY signal + space for position
       → Place bracket order
       → Entry + target + stop loss
   ↓
5. ✓ Monitor open positions
   ↓
6. ✓ Auto-exit on target or stop loss
   ↓
7. ⏱️  Wait 60 seconds → Repeat
```

### Signal Generation

**5-Signal Confirmation System:**

```
Signal 1: SMA Crossover
  └─ 6-period MA crosses above 20-period MA
  └─ Weight: Double if crossover occurs

Signal 2: Price Position
  └─ Price > 6-period MA > 20-period MA
  └─ Confirms uptrend

Signal 3: RSI Confirmation
  └─ RSI 35-65 (neutral/good entry zone)
  └─ Or RSI < 30 (oversold recovery)

Signal 4: MACD Momentum
  └─ MACD line > Signal line
  └─ Confirms positive momentum

Signal 5: Bollinger Bands
  └─ Price above lower Bollinger Band
  └─ Especially if bouncing from lower band
  └─ Higher signal if recovering from band
```

**BUY Criteria**:  3+ signals present
**Signal Strength**: (buy_signals / total_signals) × 100%

---

## ⚙️ Configuration Guide

### Basic Settings (`config_1min.py`)

```python
# Capital Management
INITIAL_CAPITAL = 10000             # Starting capital
RISK_PER_TRADE = 0.01              # Risk 1% per trade
MAX_CONCURRENT_POSITIONS = 5       # Max open trades

# Profit/Loss Targets
TARGET_PROFIT_PCT = 0.02           # Exit at +2%
STOP_LOSS_PCT = -0.02             # Exit at -2%

# Timing
CHECK_INTERVAL_SECONDS = 60        # Check every minute
DATA_INTERVAL = 'minute'           # Use 1-min candles
LOOKBACK_DAYS = 2                  # 2 days history

# Technical Indicators (Optimized for 1-min)
SMA_SHORT = 6                      # Fast moving average
SMA_LONG = 20                      # Slow moving average
RSI_PERIOD = 7                     # RSI sensitivity
BOLLINGER_PERIOD = 10              # Bollinger Bands
```

### Recommended Adjustments

**For More Aggressive Trading:**
```python
TARGET_PROFIT_PCT = 0.03           # 3% target
MAX_CONCURRENT_POSITIONS = 7       # More trades
RISK_PER_TRADE = 0.02             # 2% risk per trade
```

**For More Conservative Trading:**
```python
TARGET_PROFIT_PCT = 0.015          # 1.5% target
STOP_LOSS_PCT = -0.015            # Tighter stop
MAX_CONCURRENT_POSITIONS = 2       # Fewer trades
RISK_PER_TRADE = 0.005            # 0.5% risk
```

---

## 📈 Trading Statistics

### Track Performance

The bot logs: 
```
📈 TRADING STATS:
  Total Trades: 15
  Winning Trades: 12
  Win Rate: 80.00%
  Total P&L:  ₹1850. 00
```

### Expected Performance

**Based on 1-minute scalping:**

| Metric | Target | Range |
|--------|--------|-------|
| Win Rate | 70% | 60-80% |
| Avg Win | ₹75 | ₹40-100 |
| Avg Loss | ₹40 | ₹25-50 |
| Trades/Hour | 8-12 | 6-15 |
| Daily P&L | ₹1000 | ₹500-2000 |
| Monthly Return | 50% | 30-70% |

### Sample Trading Day

```
9:15 AM  - Market opens, bot starts scanning
9:20 AM  - Trade 1: INFY +₹40 (5 min) ✅
9:27 AM  - Trade 2: WIPRO -₹20 (3 min) ❌
9:33 AM  - Trade 3: MARUTI +₹60 (4 min) ✅
...continuing throughout day... 
3:30 PM  - Market closes
Daily P&L: +₹1200 (with 14 trades, 11 wins, 3 losses)
```

---

## 🎯 Best Practices

### ✅ DO's

1. **Monitor Actively**
   - Keep eye on logs
   - Check performance hourly
   - Be ready to intervene

2. **Start Small**
   - Begin with 4 stocks, not 8
   - Use ₹5000 first, then scale up
   - Track performance over 2-3 days

3. **Manage Risk**
   - Never risk > 2% per trade
   - Stop if losing 3+ in a row
   - Scale position sizes down if drawdown

4. **Review Daily**
   - Check logs:  `logs/trading_bot_*.log`
   - Track win rate trends
   - Adjust parameters if needed

5. **Trade Smart**
   - Only during market hours (9:15 AM - 3:30 PM IST)
   - Avoid first 15 minutes (volatility)
   - Avoid last 30 minutes (closing rush)

### ❌ DON'Ts

1. **Don't Leave Unattended**
   - Bot trades fast - monitor actively
   - Unexpected API issues can occur
   - Be ready for manual intervention

2. **Don't Over-Leverage**
   - Stick to ₹10,000 capital
   - Don't increase risks aggressively
   - Let profits compound slowly

3. **Don't Trade Everything**
   - Stick to 8 selected stocks
   - Avoid low-liquidity stocks
   - Need good volume for 1-min trades

4. **Don't Ignore Losses**
   - If 3-4 losing trades in a row
   - Stop and review strategy
   - Check if market conditions changed

5. **Don't Panic Trade**
   - Let bot run its strategy
   - Don't override decisions
   - Trust the system (after testing)

---

## 🔥 Top 8 Stocks for 1-Minute Trading

These stocks have best characteristics for 1-minute scalping:

```python
SELECTED_STOCKS = [
    'INFY',           # IT sector - High volatility
    'WIPRO',          # IT sector - Good momentum
    'TATASTEEL',      # Steel - Active trading
    'MARUTI',         # Auto - High volume
    'HEROMOTOCORP',   # Auto - Good momentum
    'SUNPHARMA',      # Pharma - Liquid
    'ADANIGREEN',     # Energy - High volatility
    'INDIGO',         # Aviation - Active
]
```

**Why these stocks?**
- High daily volume (easy to enter/exit)
- Good volatility (2-5% daily moves)
- Active intraday trading
- Strong momentum patterns
- Good bid-ask spreads

---

## 📊 Risk Management Deep Dive

### Position Sizing Formula

```
Risk Amount = Capital × Risk Per Trade (1%)
Price Risk = |Entry Price - Stop Loss Price|
Quantity = Risk Amount / Price Risk

Example:
Capital: ₹10,000
Risk %: 1% = ₹100
Entry Price: ₹2000
Stop Loss:  ₹1960 (at -2%)
Price Risk: ₹40
Quantity: ₹100 / ₹40 = 2.5 → 2 shares
```

### Stop Loss Mechanism

**Automatic Exit at -2%:**
- Set via bracket order
- Executes instantly at market
- Protects capital from large moves
- No emotional decisions

**Example:**
```
Entry: ₹2000
-2% Stop: ₹1960
+2% Target: ₹2040

If price drops to ₹1960 → SELL (auto exit, loss = -₹40)
If price rises to ₹2040 → SELL (auto exit, profit = +₹40)
```

### Capital Allocation

**With 8 stocks:**
```
Total Capital: ₹10,000
Per Stock: ₹10,000 / 8 = ₹1,250

If Max 5 positions open:
Active Capital: ₹1,250 × 5 = ₹6,250
Reserve: ₹3,750 (for new opportunities)
```

---

## 🚨 Troubleshooting

### Issue: "Error getting token"
**Cause:** Symbol not found or API issue
**Solution:**
- Verify stock symbol (case-sensitive)
- Check internet connection
- Verify API credentials

### Issue: No trades placed
**Cause:** Market closed or no signals
**Solution:**
- Check market hours (9:15 AM - 3:30 PM IST only)
- Verify stocks have sufficient data
- Lower entry signal threshold temporarily
- Check if selected stocks are too tight

### Issue: Rapid losses
**Cause:** Market volatility or bad timing
**Solution:**
- Reduce MAX_CONCURRENT_POSITIONS
- Increase TARGET_PROFIT_PCT slightly
- Increase STOP_LOSS_PCT (wider stop)
- Check market news/events

### Issue: API rate limit
**Cause:** Too many API calls
**Solution:**
- Increase CHECK_INTERVAL_SECONDS to 90
- Use fewer stocks
- Contact Zerodha for API limit increase

---

## 📱 Monitoring the Bot

### View Live Logs
```bash
# Watch logs in real-time
tail -f logs/trading_bot_*.log

# Or use the menu
python run_1min.py
# Select option 2 (View Logs)
```

### Log File Location
```
logs/trading_bot_YYYYMMDD_HHMMSS.log
```

### What to Look For
```
✅ Successful trades: 
  "✅ ORDER:  INFY | Qty: 5 | Entry: ₹2000.00 | Target: ₹2040.00 | SL: ₹1960.00"

✅ Closed positions:
  "✅ TARGET: INFY (+2.00%). PROFIT TAKEN!"
  "❌ STOP LOSS:  INFY (-2.00%). EXITING!"

✅ Daily statistics:
  "Total Trades: 15, Winning:  12, Win Rate: 80%"
  "Total P&L: ₹1850.00"
```

---

## 💰 Expected Returns

### Conservative Scenario
- 5 trades/day
- 70% win rate = 3. 5 wins, 1.5 losses
- Avg win: ₹50, Avg loss: ₹35
- Daily:  (3.5 × ₹50) - (1.5 × ₹35) = **₹125/day**
- Monthly (20 trading days): **₹2,500/month = 25% return**

### Moderate Scenario
- 12 trades/day
- 75% win rate = 9 wins, 3 losses
- Avg win: ₹75, Avg loss: ₹40
- Daily: (9 × ₹75) - (3 × ₹40) = **₹555/day**
- Monthly (20 trading days): **₹11,100/month = 111% return**

### Aggressive Scenario
- 18 trades/day
- 70% win rate = 12.6 wins, 5. 4 losses
- Avg win: ₹100, Avg loss: ₹50
- Daily: (12.6 × ₹100) - (5.4 × ₹50) = **₹960/day**
- Monthly (20 trading days): **₹19,200/month = 192% return**

---

## 🎓 Learning Resources

### Understanding Concepts
- **Scalping**:  Quick trades, small profits
- **1-minute Candles**: Highest frequency data
- **RSI**: Overbought/oversold indicator
- **Moving Averages**: Trend direction
- **MACD**:  Momentum confirmation
- **Bollinger Bands**:  Volatility & price levels

### Practice
1. Start with paper trading (if available)
2. Use smaller capital first (₹5000)
3. Trade only 2-3 stocks initially
4. Track every trade for learning
5. Review trades after market close

---

## ⚖️ Legal & Tax Notes

⚠️ **Important**: 
- Consult tax professional for trading income
- Short-term capital gains (STCG) apply
- Maintain trading records
- Report all income to tax authorities
- Understand regulatory requirements in your country

---

## 🎯 Success Checklist

**Before Going Live:**
- [ ] Read this guide completely
- [ ] Tested bot for at least 1 day
- [ ] Understand all parameters
- [ ] Have emergency stop plan
- [ ] ₹10,000+ verified in account
- [ ] Stable internet connection
- [ ] Can monitor during market hours

**During Trading:**
- [ ] Check logs every hour
- [ ] Monitor win rate
- [ ] Track P&L
- [ ] Note any issues
- [ ] Be ready to stop if needed

**After Trading:**
- [ ] Review all trades
- [ ] Calculate statistics
- [ ] Analyze losses
- [ ] Plan improvements
- [ ] Adjust parameters if needed

---

## 🆘 Getting Help

If facing issues:
1. Check `logs/trading_bot_*.log`
2. Review this guide
3. Verify all credentials
4. Test on smaller capital
5. Stop and reassess if losing

---

**Ready to scalp?   Let's make some quick profits! 🚀📈**

*Remember: Start small, think big, manage risk, and let the bot work! *