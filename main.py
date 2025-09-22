import time
import pandas as pd
from config import config
from logger import logger
from exchange_adapter import ExchangeAdapter
from data import Data
from strategy import SMACrossover
from risk import RiskManager


def run_live():
    adapter = ExchangeAdapter()
    dat = Data(adapter)
    strat = SMACrossover(fast=20, slow=50)
    risk = RiskManager()

    symbol = config.TRADING_SYMBOL
    while True:
        try:
            df = dat.get_ohlcv_df(symbol, timeframe='1m', limit=200)
            signal = strat.generate_signal(df)
            price = df['close'].iloc[-1]
            equity = adapter.fetch_balance().get('total', {}).get(config.BASE_SYMBOL, 0) if not config.PAPER_MODE else 10000
            ok, msg = risk.check_pre_trade(equity, 0)
            if not ok:
                logger.warning('Risk block: %s', msg)
                time.sleep(30)
                continue
            if signal == 1:
                size = risk.position_size(price)
                adapter.create_order(symbol, 'buy', 'market', size)
            elif signal == -1:
                size = risk.position_size(price)
                adapter.create_order(symbol, 'sell', 'market', size)
            else:
                logger.debug('No signal')
        except Exception as e:
            logger.exception('Main loop error: %s', e)
        time.sleep(30)


if _name_ == '_main_':
    run_live()