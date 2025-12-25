#!/usr/bin/env python3
"""
Master run script for 1-Minute Fast Trading Bot
"""

import sys
import os
from pathlib import Path

def print_menu():
    """Print main menu"""
    print("\n" + "="*90)
    print("⚡ FAST 1-MINUTE TRADING BOT FOR INDIAN STOCK MARKET ⚡")
    print("="*90)
    print("\n Select an option:\n")
    print("  1. Run Fast Trading Bot (1-minute trading)")
    print("  2. View Logs")
    print("  3. Exit\n")

def run_fast_trading_bot():
    """Run fast 1-minute trading bot"""
    print("\n" + "="*90)
    print("⚡ RUNNING FAST 1-MINUTE TRADING BOT")
    print("="*90)
    print("\n⚠️  IMPORTANT REMINDERS:")
    print("  ✓ Updated config_1min.py with API credentials")
    print("  ✓ Sufficient funds in Zerodha (₹10,000+)")
    print("  ✓ Market hours: 9:15 AM - 3:30 PM IST")
    
    confirm = input("\nProceed with 1-minute fast trading? (yes/no): ").strip().lower()
    if confirm == 'yes':
        os.system("python fast_trading_bot_1min. py")
    else:
        print("Aborted.")

def view_logs():
    """View recent logs"""
    log_dir = Path("logs")
    if not log_dir.exists():
        print("\nNo logs found yet.")
        return
    
    log_files = sorted(log_dir.glob("*. log"), reverse=True)
    if not log_files:
        print("\nNo log files found.")
        return
    
    print("\nRecent log files:\n")
    for idx, log_file in enumerate(log_files[:5], 1):
        print(f"  {idx}. {log_file.name}")
    
    choice = input("\nSelect log file to view (or press Enter to skip): ").strip()
    if choice and choice.isdigit() and 1 <= int(choice) <= len(log_files):
        log_file = log_files[int(choice)-1]
        os.system(f"tail -100 {log_file}")

def main():
    """Main menu loop"""
    while True:
        print_menu()
        choice = input("Enter your choice (1-3): ").strip()
        
        if choice == '1': 
            run_fast_trading_bot()
        elif choice == '2':
            view_logs()
        elif choice == '3': 
            print("\nGoodbye!   👋\n")
            sys.exit(0)
        else:
            print("\nInvalid choice. Please try again.")

if __name__ == "__main__":
    main()