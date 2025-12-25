"""
Optimized Trading Bot - Trades only the selected best stocks
"""

import pandas as pd
import numpy as np
from kiteconnect import KiteConnect
from datetime import datetime, timedelta
import logging
import time
from config import (
    API_KEY, ACCESS_TOKEN, USER_ID, INITIAL_CAPITAL, TARGET_PROFIT_PCT,
    STOP_LOSS_PCT, RISK_PER_TRADE, MAX_CONCURRENT_POSITIONS, CHECK_INTERVAL_MINUTES
)
from logger_setup import setup_logger
from utilities import (
    get_instrument_token,
    get_historical_data,
    calculate_moving_averages,
    calculate_rsi,
    calculate_macd,
    calculate_bollinger_bands,
    safe_sleep
)

logger = setup_logger(__name__)

class TradingBot:
    def __init__(self, api_key, access_token, selected_stocks):
        """Initialize trading bot"""
        self.kite = KiteConnect(api_key=api_key)
        self.kite.set_access_token(access_token)
        
        # Trading parameters
        self.initial_capital = INITIAL_CAPITAL
        self.target_profit_pct = TARGET_PROFIT_PCT
        self.stop_loss_pct = STOP_LOSS_PCT
        self.available_capital = self.initial_capital
        self.risk_per_trade = RISK_PER_TRADE
        self.num_selected_stocks = len(selected_stocks)
        self.capital_per_stock = self.initial_capital / self.num_selected_stocks
        
        self.selected_stocks = selected_stocks
        self.active_positions = {}
        self.max_concurrent_positions = MAX_CONCURRENT_POSITIONS
        
        logger.info("="*80)
        logger.info("✓ TRADING BOT INITIALIZED")
        logger.info("="*80)
        logger.info(f"Capital: ₹{self.initial_capital}")
        logger.info(f"Selected stocks: {len(selected_stocks)}")
        logger.info(f"Capital per stock: ₹{self.capital_per_stock:.2f}")
        logger.info(f"Max concurrent positions: {self.max_concurrent_positions}")
        logger.info(f"Target Profit: +{self.target_profit_pct*100:. 1f}%")
        logger.info(f"Stop Loss: {self.stop_loss_pct*100:.1f}%")
        logger.info("="*80 + "\n")
    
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
        """Calculate position size based on risk"""
        risk_amount = allocated_capital * self.risk_per_trade
        price_risk = abs(entry_price - stop_loss_price)
        
        if price_risk == 0:
            return 0
        
        quantity = int(risk_amount / price_risk)
        return max(quantity, 1)
    
    def calculate_indicators(self, df):
        """Calculate all technical indicators"""
        if df is None or len(df) < 50:
            return None
        
        df = calculate_moving_averages(df, short_window=20, long_window=50)
        df = calculate_rsi(df, period=14)
        df = calculate_macd(df)
        df = calculate_bollinger_bands(df, window=20)
        
        return df
    
    def generate_signal(self, df, symbol):
        """Generate trading signals with multiple confirmations"""
        if df is None or len(df) < 2:
            return 'HOLD', 0
        
        latest = df.iloc[-1]
        
        if pd.isna(latest['SMA_20']) or pd.isna(latest['SMA_50']) or pd.isna(latest['RSI']):
            return 'HOLD', 0
        
        buy_signals = 0
        total_signals = 0
        
        # Signal 1: Moving Average Crossover
        total_signals += 1
        if latest['SMA_20'] > latest['SMA_50']:
            buy_signals += 1
        
        # Signal 2: Price above both MAs
        total_signals += 1
        if latest['close'] > latest['SMA_20'] and latest['close'] > latest['SMA_50']:
            buy_signals += 1
        
        # Signal 3: RSI confirmation
        total_signals += 1
        if 40 <= latest['RSI'] <= 65:
            buy_signals += 1
        
        # Signal 4: MACD positive
        total_signals += 1
        if not pd.isna(latest['MACD']) and latest['MACD'] > latest['MACD_signal']: 
            buy_signals += 1
        
        # Signal 5: Bollinger Bands
        total_signals += 1
        if not pd.isna(latest['BB_lower']) and latest['close'] > latest['BB_lower']:
            buy_signals += 1
        
        signal_strength = (buy_signals / total_signals) * 100
        
        if buy_signals >= 3:
            return 'BUY', signal_strength
        elif latest['RSI'] > 75 or (latest['SMA_20'] < latest['SMA_50'] and latest['close'] < latest['SMA_20']):
            return 'SELL', 100 - signal_strength
        
        return 'HOLD', signal_strength
    
    def place_bracket_order(self, tradingsymbol, quantity, entry_price, stop_loss_price, target_price):
        """Place bracket order"""
        try:
            order = self.kite.place_order(
                variety='bo',
                tradingsymbol=tradingsymbol,
                exchange='NSE',
                transaction_type='BUY',
                quantity=quantity,
                order_type='LIMIT',
                price=entry_price,
                product='MIS',
                squareoff=target_price - entry_price,
                stoploss=entry_price - stop_loss_price
            )
            logger.info(f"✓ ORDER PLACED: {tradingsymbol} | Qty: {quantity} | Entry: ₹{entry_price:.2f} | Target: ₹{target_price:.2f} | SL: ₹{stop_loss_price:.2f}")
            return order
        except Exception as e:
            logger.error(f"Error placing bracket order: {e}")
            return None
    
    def monitor_positions(self):
        """Monitor active positions"""
        try: 
            positions = self.kite.positions()
            
            for position in positions['net']: 
                symbol = position['tradingsymbol']
                quantity = position['quantity']
                avg_price = position['average_price']
                current_price = position['last_price']
                pnl_pct = ((current_price - avg_price) / avg_price) * 100
                
                logger.info(f"📊 {symbol}: P&L = {pnl_pct:  +.2f}% | Price: ₹{current_price:.2f}")
                
                if pnl_pct <= self.stop_loss_pct * 100:
                    logger. warning(f"❌ STOP LOSS HIT: {symbol} ({pnl_pct:.2f}%). Exiting...")
                    self.exit_position(symbol, quantity)
                
                elif pnl_pct >= self.target_profit_pct * 100:
                    logger. info(f"✅ TARGET HIT: {symbol} ({pnl_pct:.2f}%). Taking profits...")
                    self.exit_position(symbol, quantity)
        
        except Exception as e: 
            logger.error(f"Error monitoring positions: {e}")
    
    def exit_position(self, tradingsymbol, quantity):
        """Exit a position"""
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
            logger.info(f"✓ POSITION CLOSED: {tradingsymbol}")
            return order_id
        except Exception as e:
            logger.error(f"Error exiting position: {e}")
            return None
    
    def get_open_positions_count(self):
        """Count current open positions"""
        try: 
            positions = self.kite. positions()
            return len([p for p in positions['net'] if p['quantity'] != 0])
        except:
            return 0
    
    def run(self, check_interval_minutes=CHECK_INTERVAL_MINUTES):
        """Main trading loop"""
        logger.info("="*80)
        logger.info("🚀 OPTIMIZED TRADING BOT STARTED")
        logger.info("="*80)
        logger.info(f"Selected Stocks ({len(self.selected_stocks)}): {', '.join(self.selected_stocks)}")
        logger.info("="*80 + "\n")
        
        cycle = 0
        
        while True:
            try:
                cycle += 1
                logger.info(f"\n📍 CYCLE #{cycle} - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
                logger.info("-"*80)
                
                # Get balance
                balance = self.get_account_balance()
                if balance: 
                    logger.info(f"💰 Available Balance: ₹{balance:. 2f}")
                
                # Monitor positions
                open_positions = self.get_open_positions_count()
                if open_positions > 0:
                    logger.info(f"📍 Open Positions: {open_positions}/{self.max_concurrent_positions}")
                    self.monitor_positions()
                
                # Scan for signals
                logger.info("\n🔍 Scanning stocks for signals...")
                logger.info("-"*80)
                
                for symbol in self.selected_stocks:
                    try:
                        token = get_instrument_token(self. kite, symbol)
                        if not token:
                            continue
                        
                        df = get_historical_data(self.kite, token, interval='15minute', days=30)
                        if df is None or df.empty:
                            continue
                        
                        df = self.calculate_indicators(df)
                        signal, strength = self.generate_signal(df, symbol)
                        
                        if signal == 'BUY' and open_positions < self.max_concurrent_positions:
                            current_price = df['close'].iloc[-1]
                            stop_loss_price = current_price * (1 + self.stop_loss_pct)
                            target_price = current_price * (1 + self.target_profit_pct)
                            
                            quantity = self.calculate_position_size(current_price, stop_loss_price, self.capital_per_stock)
                            
                            if quantity > 0:
                                logger.info(f"\n🎯 BUY SIGNAL:  {symbol} (Strength: {strength:.1f}%)")
                                self.place_bracket_order(symbol, quantity, current_price, stop_loss_price, target_price)
                                open_positions += 1
                    
                    except Exception as e: 
                        logger.error(f"Error processing {symbol}: {e}")
                        continue
                
                logger.info(f"\n⏱️  Waiting {check_interval_minutes} minutes before next cycle...")
                safe_sleep(check_interval_minutes * 60)
            
            except KeyboardInterrupt: 
                logger.info("\n⚠️  Trading bot interrupted by user")
                break
            except Exception as e: 
                logger.error(f"Error in main loop: {e}")
                safe_sleep(60)

def main():
    """Main function"""
    # Update these with stocks from smart_stock_selector. py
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
    
    bot = TradingBot(API_KEY, ACCESS_TOKEN, SELECTED_STOCKS)
    bot.run(check_interval_minutes=CHECK_INTERVAL_MINUTES)

if __name__ == "__main__":
    main()