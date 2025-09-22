import numpy as np

class SMACrossover:
    """Simple SMA crossover strategy: fast SMA cross above slow SMA -> buy; opposite -> sell."""
    def _init_(self, fast=20, slow=50):
        self.fast = fast
        self.slow = slow

    def generate_signal(self, df):
        df = df.copy()
        df['sma_fast'] = df['close'].rolling(self.fast).mean()
        df['sma_slow'] = df['close'].rolling(self.slow).mean()
        df.dropna(inplace=True)
        if len(df) < 2:
            return 0
        # last two rows
        prev = df.iloc[-2]
        last = df.iloc[-1]
        # cross up
        if prev.sma_fast <= prev.sma_slow and last.sma_fast > last.sma_slow:
            return 1
        # cross down
        if prev.sma_fast >= prev.sma_slow and last.sma_fast < last.sma_slow:
            return -1
        return 0