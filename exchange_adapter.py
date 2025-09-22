import ccxt
from config import config
from logger import logger

class ExchangeAdapter:
    def _init_(self):
        ex_name = config.EXCHANGE
        exchange_cls = getattr(ccxt, ex_name)
        self.exchange = exchange_cls({
            'apiKey': config.API_KEY,
            'secret': config.API_SECRET,
            'enableRateLimit': True,
            'options': {'defaultType': 'spot'}
        })
        logger.info(f'Connected to exchange {ex_name}')

    def fetch_ohlcv(self, symbol: str, timeframe='1m', limit=500):
        return self.exchange.fetch_ohlcv(symbol, timeframe=timeframe, limit=limit)

    def fetch_balance(self):
        return self.exchange.fetch_balance()

    def create_order(self, symbol, side, order_type, amount, price=None, params=None):
        if config.PAPER_MODE:
            logger.info(f'PAPER ORDER -> {side} {amount} {symbol} @ {price} ({order_type})')
            return {'id': 'paper-' + side}
        kwargs = params or {}
        logger.info(f'Placing order -> {side} {amount} {symbol} @ {price} ({order_type})')
        return self.exchange.create_order(symbol, order_type, side, amount, price, kwargs)