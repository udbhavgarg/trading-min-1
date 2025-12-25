"""
Backtesting engine to test trading strategy on historical data
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import logging
from logger_setup import setup_logger
from utilities import (
    calculate_moving_averages,
    calculate_rsi,
    calculate_macd,
    calculate_bollinger_bands
)

logger = setup_logger(__name__)

class BacktestingEngine:
    def __init__(self, initial_capital=10000, target_profit_pct=0.05, stop_loss_pct=-0.05):
        """Initialize backtesting engine"""
        self.initial_capital = initial_capital
        self. target_profit_pct = target_profit_pct
        self.stop_loss_pct = stop_loss_pct
        self.capital = initial_capital
        self.trades = []
        self.equity_curve = [initial_capital]
    
    def calculate_indicators(self, df):
        """Calculate all indicators"""
        if df is None or len(df) < 50:
            return None
        
        df = calculate_moving_averages(df, short_window=20, long_window=50)
        df = calculate_rsi(df, period=14)
        df = calculate_macd(df)
        df = calculate_bollinger_bands(df, window=20)
        
        return df
    
    def generate_signal(self, df):
        """Generate signal"""
        if df is None or len(df) < 2:
            return 'HOLD'
        
        latest = df. iloc[-1]
        
        if pd.isna(latest['SMA_20']) or pd.isna(latest['SMA_50']):
            return 'HOLD'
        
        buy_signals = 0
        total_signals = 5
        
        if latest['SMA_20'] > latest['SMA_50']: 
            buy_signals += 1
        if latest['close'] > latest['SMA_20'] and latest['close'] > latest['SMA_50']:
            buy_signals += 1
        if 40 <= latest['RSI'] <= 65:
            buy_signals += 1
        if not pd.isna(latest['MACD']) and latest['MACD'] > latest['MACD_signal']:
            buy_signals += 1
        if not pd.isna(latest['BB_lower']) and latest['close'] > latest['BB_lower']: 
            buy_signals += 1
        
        if buy_signals >= 3:
            return 'BUY'
        elif latest['RSI'] > 75:
            return 'SELL'
        
        return 'HOLD'
    
    def backtest(self, df):
        """Run backtest"""
        df = df.copy().reset_index(drop=True)
        df = self.calculate_indicators(df)
        
        position = None
        entry_price = None
        entry_index = None
        
        for i in range(len(df)):
            if position is None:
                signal = self.generate_signal(df.iloc[: i+1])
                if signal == 'BUY':
                    position = 'LONG'
                    entry_price = df.iloc[i]['close']
                    entry_index = i
                    stop_loss = entry_price * (1 + self.stop_loss_pct)
                    target = entry_price * (1 + self. target_profit_pct)
            
            elif position == 'LONG': 
                current_price = df.iloc[i]['close']
                pnl_pct = (current_price - entry_price) / entry_price
                
                if current_price <= stop_loss or current_price >= target:
                    exit_price = current_price
                    pnl = (exit_price - entry_price)
                    self.capital += pnl
                    
                    trade = {
                        'entry_date': df.iloc[entry_index]['date'],
                        'exit_date': df.iloc[i]['date'],
                        'entry_price': entry_price,
                        'exit_price': exit_price,
                        'pnl': pnl,
                        'pnl_pct': pnl_pct * 100,
                        'days_held': (df.iloc[i]['date'] - df.iloc[entry_index]['date']).days
                    }
                    self. trades.append(trade)
                    self.equity_curve.append(self.capital)
                    position = None
        
        return self.get_performance_report()
    
    def get_performance_report(self):
        """Generate performance report"""
        df_trades = pd.DataFrame(self.trades)
        
        if df_trades.empty:
            report = {
                'total_trades': 0,
                'winning_trades': 0,
                'losing_trades': 0,
                'win_rate': 0,
                'total_pnl': 0,
                'final_capital': self.capital,
                'roi': 0
            }
        else:
            winning_trades = (df_trades['pnl'] > 0).sum()
            losing_trades = (df_trades['pnl'] < 0).sum()
            
            report = {
                'total_trades': len(df_trades),
                'winning_trades': winning_trades,
                'losing_trades': losing_trades,
                'win_rate': (winning_trades / len(df_trades)) * 100 if len(df_trades) > 0 else 0,
                'total_pnl':  df_trades['pnl']. sum(),
                'total_pnl_pct': df_trades['pnl_pct'].sum(),
                'avg_pnl_per_trade': df_trades['pnl'].mean(),
                'final_capital': self.capital,
                'roi': ((self.capital - self.initial_capital) / self.initial_capital) * 100
            }
        
        return report, df_trades
    
    def print_report(self, report, trades_df):
        """Print backtest report"""
        print("\n" + "="*80)
        print("BACKTEST REPORT")
        print("="*80)
        print(f"Initial Capital: ₹{self. initial_capital:. 2f}")
        print(f"Final Capital: ₹{report['final_capital']:.2f}")
        print(f"Total P&L: ₹{report['total_pnl']:. 2f}")
        print(f"ROI: {report['roi']:.2f}%")
        print(f"\nTrade Statistics:")
        print(f"Total Trades: {report['total_trades']}")
        print(f"Winning Trades: {report['winning_trades']}")
        print(f"Losing Trades: {report['losing_trades']}")
        print(f"Win Rate: {report['win_rate']:.2f}%")
        print(f"Avg P&L per Trade: ₹{report['avg_pnl_per_trade']:. 2f}")
        print("="*80 + "\n")