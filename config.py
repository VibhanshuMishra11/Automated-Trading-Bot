from dotenv import load_dotenv
import os

load_dotenv()

class Config:
    EXCHANGE = os.getenv('EXCHANGE', 'binance')
    API_KEY = os.getenv('API_KEY')
    API_SECRET = os.getenv('API_SECRET')
    PAPER_MODE = os.getenv('PAPER_MODE', 'true').lower() == 'true'
    TRADING_SYMBOL = os.getenv('TRADING_SYMBOL', 'BTC/USDT')
    POSITION_SIZE_USD = float(os.getenv('POSITION_SIZE_USD', '100'))
    MAX_DRAWDOWN_PCT = float(os.getenv('MAX_DRAWDOWN_PCT', '10'))
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')

config = Config()