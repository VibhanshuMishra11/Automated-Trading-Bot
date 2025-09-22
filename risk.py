from config import config

class RiskManager:
    def _init_(self):
        self.max_drawdown_pct = config.MAX_DRAWDOWN_PCT
        self.position_size_usd = config.POSITION_SIZE_USD
        self.peak_equity = None

    def position_size(self, price):
        # USD-based position sizing — conservative: floor to 6 decimals
        size = self.position_size_usd / price
        return round(size, 6)

    def check_pre_trade(self, equity, exposure_usd):
        # simple pre-trade check: max drawdown
        if self.peak_equity is None or equity > self.peak_equity:
            self.peak_equity = equity
        drawdown = (self.peak_equity - equity) / self.peak_equity * 100 if self.peak_equity else 0
        if drawdown > self.max_drawdown_pct:
            return False, f'Max drawdown exceeded: {drawdown:.2f}%'
        # future: add leverage checks, per-symbol exposure, etc.
        return True, 'OK'