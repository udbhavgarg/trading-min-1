"""
Fast 1-Minute Trading Bot - Ultra-short term scalping for Indian stock market
"""

import pandas as pd
import numpy as np
from kiteconnect import KiteConnect
from datetime import datetime, timedelta
import logging
import time
from config_1min import (
    API_KEY, ACCESS_TOKEN, USER_ID, INITIAL_CAPITAL, TARGET_PROFIT_PCT,
    STOP_LOSS_PCT, RISK_PER_TRADE, MAX_CONCURRENT_POSITIONS, CHECK_INTERVAL_SECONDS,
    DATA_INTERVAL, LOOKBACK_DAYS, SMA_SHORT, SMA_LONG, RSI_PERIOD, BOLLINGER_PERIOD
)
from logger_setup import setup_logger
from utilities_1min import (
    get_instrument_token,
    get_historical_data,
    calculate_moving_averages_fast,
    calculate_rsi_fast,
    calculate_macd,
    calculate_bollinger_bands_fast,
    calculate_momentum_fast
)

logger = setup_logger(__name__)

class FastTradingBot1Min:
    def __init__(self, api_key, access_token, selected_stocks):
        """Initialize 1-minute fast trading bot"""
        self.kite = KiteConnect(api_key=api_key)
        self.kite.set_access_token(access_token)
        
        # Trading parameters optimized for 1-minute trading
        self.initial_capital = INITIAL_CAPITAL
        self. target_profit_pct = TARGET_PROFIT_PCT
        self.stop_loss_pct = STOP_LOSS_PCT
        self.available_capital = self.initial_capital
        self. risk_per_trade = RISK_PER_TRADE
        self.num_selected_stocks = len(selected_stocks)
        self.capital_per_stock = self.initial_capital / self.num_selected_stocks
        
        # 1-minute specific settings
        self.selected_stocks = selected_stocks
        self.active_positions = {}
        self.max_concurrent_positions = MAX_CONCURRENT_POSITIONS
        self.check_interval_seconds = CHECK_INTERVAL_SECONDS
        self.data_interval = DATA_INTERVAL
        
        # Track trade statistics
        self.trade_count = 0
        self.winning_trades = 0
        self.total_pnl = 0
        
        logger.info("="*90)
        logger.info("⚡ FAST 1-MINUTE TRADING BOT INITIALIZED ⚡")
        logger.info("="*90)
        logger.info(f"Capital: ₹{self.initial_capital}")
        logger.info(f"Selected stocks: {len(selected_stocks)}")
        logger.info(f"Capital per stock: ₹{self.capital_per_stock:.2f}")
        logger.info(f"Max concurrent positions: {self.max_concurrent_positions}")
        logger.info(f"Check interval: {self.check_interval_seconds} seconds")
        logger.info(f"Data interval: {self.data_interval}")
        logger.info(f"Target Profit: +{self.target_profit_pct*100:.1f}% | Stop Loss: {self.stop_loss_pct*100:.1f}%")
        logger.info(f"SMA Periods: {SMA_SHORT}/{SMA_LONG} | RSI: {RSI_PERIOD} | BB: {BOLLINGER_PERIOD}")
        logger.info("="*90 + "\n")
    
    def get_account_balance(self):
        """Fetch current account balance"""
        try: 
            profile = self.kite.profile()
            balance = profile['equity']['available_margin']
            return balance
        except Exception as e:
            logger. error(f"Error fetching balance: {e}")
            return None
    
    def calculate_position_size(self, entry_price, stop_loss_price, allocated_capital):
        """Calculate position size for 1-minute trading"""
        risk_amount = allocated_capital * self.risk_per_trade
        price_risk = abs(entry_price - stop_loss_price)
        
        if price_risk == 0:
            return 0
        
        quantity = int(risk_amount / price_risk)
        return max(quantity, 1)
    
    def calculate_indicators_fast(self, df):
        """Calculate all indicators optimized for 1-minute"""
        if df is None or len(df) < 30:
            return None
        
        df = calculate_moving_averages_fast(df, short_window=SMA_SHORT, long_window=SMA_LONG)
        df = calculate_rsi_fast(df, period=RSI_PERIOD)
        df = calculate_macd(df)
        df = calculate_bollinger_bands_fast(df, window=BOLLINGER_PERIOD)
        
        return df
    
    def generate_signal_fast(self, df, symbol):
        """
        Generate trading signals optimized for 1-minute scalping
        More aggressive entry/exit criteria
        """
        if df is None or len(df) < 2:
            return 'HOLD', 0
        
        latest = df.iloc[-1]
        prev = df.iloc[-2] if len(df) > 1 else latest
        
        if pd.isna(latest['SMA_short']) or pd.isna(latest['SMA_long']) or pd.isna(latest['RSI']):
            return 'HOLD', 0
        
        buy_signals = 0
        total_signals = 0
        
        # Signal 1: SMA Crossover
        total_signals += 1
        if latest['SMA_short'] > latest['SMA_long'] and prev['SMA_short'] <= prev['SMA_long']: 
            buy_signals += 2
        elif latest['SMA_short'] > latest['SMA_long']: 
            buy_signals += 1
        
        # Signal 2: Price above both MAs
        total_signals += 1
        if latest['close'] > latest['SMA_short'] > latest['SMA_long']: 
            buy_signals += 1
        
        # Signal 3: RSI confirmation
        total_signals += 1
        if 35 <= latest['RSI'] <= 65:
            buy_signals += 1
        elif latest['RSI'] < 30:
            buy_signals += 1.5
        
        # Signal 4: MACD positive
        total_signals += 1
        if not pd.isna(latest['MACD']) and latest['MACD'] > latest['MACD_signal']: 
            buy_signals += 1
        
        # Signal 5: Bollinger Bands
        total_signals += 1
        if not pd.isna(latest['BB_lower']) and latest['close'] > latest['BB_lower']:
            if latest['close'] < latest['BB_middle']:
                buy_signals += 1.5
            else:
                buy_signals += 0.5
        
        # Signal 6: Momentum
        total_signals += 1
        momentum = (latest['close'] - prev['close']) / prev['close'] * 100
        if 0.05 < momentum < 1.5:
            buy_signals += 1
        
        signal_strength = (buy_signals / total_signals) * 100
        
        if buy_signals >= 3:
            return 'BUY', signal_strength
        
        elif latest['RSI'] > 80 or (latest['close'] < latest['SMA_short'] and prev['close'] >= prev['SMA_short']):
            return 'SELL', 100 - signal_strength
        
        return 'HOLD', signal_strength
    
    def place_bracket_order_fast(self, tradingsymbol, quantity, entry_price, stop_loss_price, target_price):
        """
        Place bracket order for fast 1-minute trading
        """
        try:
            order = self.kite.place_order(
                variety='bo',
                tradingsymbol=tradingsymbol,
                exchange='NSE',
                transaction_type='BUY',
                quantity=quantity,
                order_type='MARKET',
                price=entry_price,
                product='MIS',
                squareoff=target_price - entry_price,
                stoploss=entry_price - stop_loss_price
            )
            logger.info(f"✅ ORDER:  {tradingsymbol} | Qty: {quantity} | Entry: ₹{entry_price:. 2f} | Target: ₹{target_price:.2f} | SL: ₹{stop_loss_price:.2f}")
            self.trade_count += 1
            return order
        except Exception as e: 
            logger.error(f"Error placing order: {e}")
            return None
    
    def monitor_positions_aggressive(self):
        """Monitor positions aggressively for 1-minute trading"""
        try:
            positions = self.kite.positions()
            
            for position in positions['net']: 
                symbol = position['tradingsymbol']
                quantity = position['quantity']
                avg_price = position['average_price']
                current_price = position['last_price']
                pnl = current_price - avg_price
                pnl_pct = (pnl / avg_price) * 100
                
                logger.info(f"📊 {symbol}:  P&L = {pnl_pct: +.2f}% (₹{pnl: +.2f}) | Price: ₹{current_price:.2f}")
                
                if pnl_pct <= self.stop_loss_pct * 100:
                    logger.warning(f"❌ STOP LOSS:  {symbol} ({pnl_pct:. 2f}%). EXITING!")
                    self.exit_position(symbol, quantity)
                
                elif pnl_pct >= self.target_profit_pct * 100:
                    logger. info(f"✅ TARGET:  {symbol} ({pnl_pct:.2f}%). PROFIT TAKEN!")
                    self.exit_position(symbol, quantity)
                    self.winning_trades += 1
                    self.total_pnl += pnl
        
        except Exception as e: 
            logger.error(f"Error monitoring:  {e}")
    
    def exit_position(self, tradingsymbol, quantity):
        """Exit position immediately"""
        try:
            order_id = self.kite.place_order(
                variety='regular',
                tradingsymbol=tradingsymbol,
                exchange='NSE',
                transaction_type='SELL',
                quantity=quantity,
                order_type='MARKET',
                product='MIS'
            )
            logger.info(f"✓ CLOSED:  {tradingsymbol}")
            return order_id
        except Exception as e:
            logger.error(f"Error exiting:  {e}")
            return None
    
    def get_open_positions_count(self):
        """Count open positions"""
        try:
            positions = self.kite.positions()
            return len([p for p in positions['net'] if p['quantity'] != 0])
        except:
            return 0
    
    def print_stats(self):
        """Print trading statistics"""
        logger.info(f"\n📈 TRADING STATS:")
        logger.info(f"  Total Trades: {self.trade_count}")
        logger.info(f"  Winning Trades: {self.winning_trades}")
        if self.trade_count > 0:
            win_rate = (self.winning_trades / self.trade_count) * 100
            logger.info(f"  Win Rate: {win_rate:.2f}%")
        logger.info(f"  Total P&L: ₹{self.total_pnl:+.2f}")
    
    def run(self, check_interval_seconds=CHECK_INTERVAL_SECONDS):
        """
        Main trading loop for 1-minute trading
        """
        logger.info("="*90)
        logger.info("⚡ FAST 1-MINUTE TRADING BOT STARTED ⚡")
        logger.info("="*90)
        logger.info(f"Selected Stocks: {', '.join(self.selected_stocks)}")
        logger.info(f"Trading Window: 1 MINUTE | Check Interval: {check_interval_seconds}s")
        logger.info("="*90 + "\n")
        
        cycle = 0
        
        while True:
            try:
                cycle += 1
                cycle_start = datetime.now()
                logger.info(f"\n⚡ CYCLE #{cycle} - {cycle_start.strftime('%Y-%m-%d %H:%M:%S')}")
                logger.info("-"*90)
                
                balance = self.get_account_balance()
                if balance: 
                    logger.info(f"💰 Balance: ₹{balance:.2f}")
                
                open_positions = self.get_open_positions_count()
                if open_positions > 0:
                    logger.info(f"📍 Open Positions: {open_positions}/{self.max_concurrent_positions}")
                    self.monitor_positions_aggressive()
                
                logger.info("\n🔍 Scanning stocks (1-minute candles)...")
                logger.info("-"*90)
                
                for symbol in self.selected_stocks:
                    try:
                        token = get_instrument_token(self.kite, symbol)
                        if not token:
                            continue
                        
                        df = get_historical_data(self.kite, token, interval='minute', days=LOOKBACK_DAYS)
                        if df is None or df.empty or len(df) < 30:
                            continue
                        
                        df = self.calculate_indicators_fast(df)
                        if df is None: 
                            continue
                        
                        signal, strength = self.generate_signal_fast(df, symbol)
                        
                        if signal == 'BUY' and open_positions < self.max_concurrent_positions:
                            current_price = df['close'].iloc[-1]
                            stop_loss_price = current_price * (1 + self.stop_loss_pct)
                            target_price = current_price * (1 + self.target_profit_pct)
                            
                            quantity = self.calculate_position_size(current_price, stop_loss_price, self.capital_per_stock)
                            
                            if quantity > 0:
                                logger.info(f"\n🎯 BUY:  {symbol} | Strength: {strength:.1f}% | Price: ₹{current_price:.2f}")
                                self.place_bracket_order_fast(symbol, quantity, current_price, stop_loss_price, target_price)
                                open_positions += 1
                    
                    except Exception as e: 
                        logger.error(f"Error processing {symbol}: {e}")
                        continue
                
                cycle_time = (datetime.now() - cycle_start).total_seconds()
                remaining_time = max(0, check_interval_seconds - cycle_time)
                
                if remaining_time > 0:
                    logger.info(f"\n⏱️  Waiting {remaining_time:.1f}s until next cycle...")
                    time. sleep(remaining_time)
                else:
                    logger.warning(f"⚠️  Cycle took {cycle_time:.1f}s (longer than {check_interval_seconds}s! )")
                    time.sleep(1)
            
            except KeyboardInterrupt: 
                logger.info("\n⚠️  Bot interrupted by user")
                self.print_stats()
                break
            except Exception as e: 
                logger.error(f"Error:  {e}")
                time.sleep(5)

def main():
    """Main function"""
    SELECTED_STOCKS = [
        'INFY', 'WIPRO', 'TATASTEEL', 'MARUTI',
        'HEROMOTOCORP', 'SUNPHARMA', 'ADANIGREEN', 'INDIGO'
    ]
    
    bot = FastTradingBot1Min(API_KEY, ACCESS_TOKEN, SELECTED_STOCKS)
    bot.run(check_interval_seconds=CHECK_INTERVAL_SECONDS)

if __name__ == "__main__":
    main()