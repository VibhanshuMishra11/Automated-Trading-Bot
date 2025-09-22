import pandas as pd

class SimpleBacktester:
    def _init_(self, strategy, starting_cash=10000):
        self.strategy = strategy
        self.cash = starting_cash
        self.position = 0.0
        self.history = []

    def run(self, df):
        for idx in range(len(df)):
            window = df.iloc[:idx+1]
            signal = self.strategy.generate_signal(window)
            price = window['close'].iloc[-1]
            # buy signal
            if signal == 1 and self.position == 0:
                size = self.cash * 0.1 / price  # fixed 10% allocation per trade
                self.position += size
                self.cash -= size * price
                self.history.append((window.index[-1], 'buy', price, size))
            # sell signal
            if signal == -1 and self.position > 0:
                self.cash += self.position * price
                self.history.append((window.index[-1], 'sell', price, self.position))
                self.position = 0
        # final portfolio value
        final = self.cash + self.position * df['close'].iloc[-1]
        return dict(final_value=final, cash=self.cash, position=self.position, trades=self.history)