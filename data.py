import pandas as pd
from exchange_adapter import ExchangeAdapter

class Data:
    def _init_(self, adapter: ExchangeAdapter):
        self.adapter = adapter

    def get_ohlcv_df(self, symbol, timeframe='1m', limit=500):
        raw = self.adapter.fetch_ohlcv(symbol, timeframe=timeframe, limit=limit)
        df = pd.DataFrame(raw, columns=['timestamp','open','high','low','close','volume'])
        df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
        df.set_index('timestamp', inplace=True)
        return df