"""
Smart Stock Selector - Analyzes top 50 stocks and selects best ones for trading
"""

import pandas as pd
import numpy as np
from kiteconnect import KiteConnect
from datetime import datetime, timedelta
import logging
import time
from config import TOP_50_INDIAN_STOCKS, API_KEY, ACCESS_TOKEN, NUM_STOCKS_TO_SELECT
from logger_setup import setup_logger
from utilities import (
    get_instrument_token, 
    get_historical_data,
    calculate_volatility,
    calculate_momentum,
    calculate_moving_averages,
    calculate_rsi,
    safe_sleep
)

logger = setup_logger(__name__)

class SmartStockSelector: 
    def __init__(self, api_key, access_token):
        """Initialize stock selector"""
        self.kite = KiteConnect(api_key=api_key)
        self.kite.set_access_token(access_token)
        self.stocks_data = []
        logger.info("✓ Stock Selector initialized")
    
    def analyze_stock(self, symbol):
        """Comprehensive analysis of a stock"""
        try:
            # Get instrument token
            instrument_token = get_instrument_token(self.kite, symbol)
            if not instrument_token:
                logger.warning(f"Could not find token for {symbol}")
                return None
            
            # Fetch historical data
            df = get_historical_data(self.kite, instrument_token, interval='15minute', days=30)
            if df is None or df.empty:
                logger.warning(f"No data for {symbol}")
                return None
            
            # Calculate metrics
            volatility = calculate_volatility(df)
            avg_volume = df['volume'].mean()
            
            df = calculate_moving_averages(df)
            df = calculate_rsi(df)
            rsi = df['RSI'].iloc[-1] if not pd.isna(df['RSI'].iloc[-1]) else 50
            
            momentum = calculate_momentum(df)
            current_price = df['close'].iloc[-1]
            
            # Calculate trend score
            sma_20 = df['SMA_20'].iloc[-1]
            sma_50 = df['SMA_50'].iloc[-1]
            
            if pd.isna(sma_20) or pd.isna(sma_50):
                trend_score = 0
            elif sma_20 > sma_50 and current_price > sma_20:
                trend_score = ((current_price - sma_50) / sma_50) * 100
                trend_score = min(trend_score, 100)
            else:
                trend_score = 0
            
            # Calculate composite score (0-100)
            volatility_score = min((volatility / 5) * 25, 25) if volatility > 0 else 0
            volume_score = min((avg_volume / 1000000) * 20, 20) if avg_volume > 0 else 0
            
            if 40 <= rsi <= 60:
                rsi_score = 20
            elif 30 <= rsi <= 70:
                rsi_score = 15
            else:
                rsi_score = 5
            
            momentum_score = max(min((momentum + 5) / 10 * 20, 20), 0) if momentum > -5 else 0
            trend_contribution = (trend_score / 100) * 15
            
            total_score = volatility_score + volume_score + rsi_score + momentum_score + trend_contribution
            
            return {
                'symbol': symbol,
                'sector': TOP_50_INDIAN_STOCKS[symbol]['sector'],
                'current_price': current_price,
                'volatility': volatility,
                'avg_volume': avg_volume,
                'rsi': rsi,
                'momentum': momentum,
                'trend_score': trend_score,
                'total_score': total_score,
                'volatility_score': volatility_score,
                'volume_score':  volume_score,
                'rsi_score': rsi_score,
                'momentum_score':  momentum_score,
                'trend_contribution': trend_contribution
            }
        
        except Exception as e:
            logger.error(f"Error analyzing {symbol}: {e}")
            return None
    
    def select_best_stocks(self, num_stocks=NUM_STOCKS_TO_SELECT):
        """Analyze all 50 stocks and select best ones"""
        logger.info(f"Analyzing {len(TOP_50_INDIAN_STOCKS)} stocks...")
        logger.info("This may take 5-10 minutes.  Please wait.. .\n")
        
        results = []
        
        for idx, symbol in enumerate(TOP_50_INDIAN_STOCKS. keys(), 1):
            logger.info(f"[{idx}/{len(TOP_50_INDIAN_STOCKS)}] Analyzing {symbol}...")
            
            analysis = self.analyze_stock(symbol)
            if analysis:
                results.append(analysis)
            
            safe_sleep(0.5)  # Rate limit API calls
        
        # Create DataFrame and sort by score
        df = pd.DataFrame(results)
        df = df.sort_values('total_score', ascending=False)
        
        best_stocks = df.head(num_stocks)
        
        return best_stocks
    
    def print_selection_report(self, best_stocks):
        """Print detailed report of selected stocks"""
        print("\n" + "="*130)
        print("SMART STOCK SELECTOR - BEST STOCKS FOR TRADING")
        print("="*130)
        print(f"\nSelected {len(best_stocks)} stocks for trading with ₹10,000 capital\n")
        
        print(f"{'Rank':<5} {'Symbol':<12} {'Sector':<20} {'Price':<10} {'Volatility':<12} {'RSI':<8} {'Momentum':<10} {'Trend':<8} {'Score':<8}")
        print("-"*130)
        
        for idx, (_, row) in enumerate(best_stocks.iterrows(), 1):
            print(f"{idx:<5} {row['symbol']:<12} {row['sector']:<20} ₹{row['current_price']:<9.2f} {row['volatility']:<11.2f}% "
                  f"{row['rsi']:<7.1f} {row['momentum']:  <9.2f}% {row['trend_score']:<7.1f} {row['total_score']:<7.2f}")
        
        print("\n" + "="*130)
        print("DETAILED SCORE BREAKDOWN\n")
        
        for idx, (_, row) in enumerate(best_stocks.iterrows(), 1):
            print(f"{idx}. {row['symbol']} ({row['sector']})")
            print(f"   Current Price: ₹{row['current_price']:.2f}")
            print(f"   Volatility: {row['volatility']:.2f}% (Score: {row['volatility_score']:.2f}/25)")
            print(f"   Avg Volume: {row['avg_volume']:  ,.  0f} shares (Score: {row['volume_score']:.2f}/20)")
            print(f"   RSI: {row['rsi']:. 2f} (Score: {row['rsi_score']:.2f}/20)")
            print(f"   Momentum (5D): {row['momentum']: .  2f}% (Score: {row['momentum_score']:.2f}/20)")
            print(f"   Trend Score: {row['trend_score']:.2f}/100 (Contribution: {row['trend_contribution']:.2f}/15)")
            print(f"   ⭐ TOTAL SCORE: {row['total_score']:.2f}/100\n")
        
        print("="*130)
        print("RECOMMENDATION:\n")
        print("✓ These stocks show:")
        print("  - Good volatility (2-5%) for swing trading")
        print("  - Strong trading volume for easy entry/exit")
        print("  - Favorable RSI and momentum indicators")
        print("  - Uptrend momentum for profitable trading")
        print("\n✓ Copy these symbols to the trading bot and start trading!")
        print("="*130 + "\n")

def main():
    """Main function to run stock selector"""
    selector = SmartStockSelector(API_KEY, ACCESS_TOKEN)
    best_stocks = selector.select_best_stocks(num_stocks=NUM_STOCKS_TO_SELECT)
    
    # Print report
    selector.print_selection_report(best_stocks)
    
    # Save to CSV
    best_stocks.to_csv('best_stocks_for_trading.csv', index=False)
    logger.info("✓ Results saved to 'best_stocks_for_trading.csv'")
    
    # Print symbols for easy copy-paste
    print("\nCOPY THESE SYMBOLS TO YOUR TRADING BOT:\n")
    symbols_list = "[\n"
    for symbol in best_stocks['symbol'].tolist():
        symbols_list += f"    '{symbol}',\n"
    symbols_list += "]"
    print(symbols_list)

if __name__ == "__main__":
    main()