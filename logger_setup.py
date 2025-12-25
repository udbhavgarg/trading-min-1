"""
Setup logging for the trading bot
"""

import logging
import sys
import os
from datetime import datetime

def setup_logger(name):
    """
    Setup logger with both file and console handlers
    
    Args:
        name: Logger name (usually __name__)
        
    Returns:
        Configured logger instance
    """
    log_dir = "logs"
    if not os. path.exists(log_dir):
        os.makedirs(log_dir)
    
    # Create logger
    logger = logging. getLogger(name)
    logger.setLevel(logging.DEBUG)
    
    # Create formatters
    detailed_formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    simple_formatter = logging.Formatter(
        '%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%H:%M:%S'
    )
    
    # File handler (detailed logs)
    log_filename = os.path.join(log_dir, f"trading_bot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log")
    file_handler = logging.FileHandler(log_filename)
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(detailed_formatter)
    logger.addHandler(file_handler)
    
    # Console handler (simple logs)
    console_handler = logging.StreamHandler(sys. stdout)
    console_handler. setLevel(logging.INFO)
    console_handler.setFormatter(simple_formatter)
    logger.addHandler(console_handler)
    
    return logger