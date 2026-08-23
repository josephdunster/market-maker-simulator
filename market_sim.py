import numpy as np


class FairValue:
    # Random walk model of the 'true' price of the asset.

    def __init__(self, start_price=100.0, volatility=0.15, seed=None):
        self.price = start_price
        self.volatility = volatility
        self.rng = np.random.default_rng(seed)
        self.history = [start_price]

    def step(self):
        # move the price by a random amount (a random walk)
        change = self.rng.normal(0, self.volatility)
        self.price += change
        self.history.append(self.price)
        return self.price


class MarketMaker:
    # Quotes bid/ask prices around fair value and manages inventory risk.

    def __init__(self, spread=1.0, skew_factor=0.05, quote_size=1.0):
        self.spread = spread            # gap between bid and ask
        self.skew_factor = skew_factor  # how strongly to lean against inventory
        self.quote_size = quote_size    # size quoted on each side

        self.inventory = 0.0   # units held (positive = long, negative = short)
        self.cash = 0.0        # cash gained/lost from trades so far

        self.pnl_history = []
        self.inventory_history = []

    def get_quote(self, fair_value):
        # lean the quote away from current inventory, to encourage trades
        # that bring inventory back toward zero
        skew = -self.skew_factor * self.inventory
        mid_price = fair_value + skew

        bid = mid_price - self.spread / 2
        ask = mid_price + self.spread / 2
        return bid, ask

    def fill_order(self, side, price, size):
        # "side" is from the counterparty's point of view
        if side == "buy":
            # counterparty bought from us: inventory down, cash up
            self.inventory -= size
            self.cash += price * size
        elif side == "sell":
            # counterparty sold to us: inventory up, cash down
            self.inventory += size
            self.cash -= price * size

    def mark_to_market(self, fair_value):
        # cash plus the value of current inventory at the true fair value
        return self.cash + self.inventory * fair_value

    def record(self, fair_value):
        # log P&L and inventory once per step, whether or not a trade happened
        self.pnl_history.append(self.mark_to_market(fair_value))
        self.inventory_history.append(self.inventory)


class NoiseTrader:
    # Trades randomly, with no opinion on price.

    def __init__(self, trade_probability=0.6, size=1.0, seed=None):
        self.trade_probability = trade_probability
        self.size = size
        self.rng = np.random.default_rng(seed)

    def decide(self):
        # most steps, do nothing
        if self.rng.random() > self.trade_probability:
            return None
        # otherwise, buy or sell with equal probability
        if self.rng.random() < 0.5:
            return "buy"
        return "sell"


def run_simulation(n_steps=2000, seed=42):
    # Run one full trading session and return the results.

    fair_value = FairValue(start_price=100.0, volatility=0.15, seed=seed)
    market_maker = MarketMaker(spread=1.0, skew_factor=0.05, quote_size=1.0)
    noise_trader = NoiseTrader(trade_probability=0.6, size=1.0, seed=None if seed is None else seed + 1)

    mid_quote_history = []
    fills = []

    for step in range(n_steps):
        current_fair_value = fair_value.step()

        bid, ask = market_maker.get_quote(current_fair_value)
        mid_quote_history.append((bid + ask) / 2)

        side = noise_trader.decide()

        if side == "buy":
            # noise trader buys, so they pay our ask
            market_maker.fill_order("buy", ask, noise_trader.size)
            fills.append({"step": step, "side": "buy", "price": ask, "size": noise_trader.size})
        elif side == "sell":
            # noise trader sells, so they receive our bid
            market_maker.fill_order("sell", bid, noise_trader.size)
            fills.append({"step": step, "side": "sell", "price": bid, "size": noise_trader.size})

        market_maker.record(current_fair_value)

    return {
        "fair_value": fair_value.history[1:], 
        "mid_quote": mid_quote_history,
        "pnl": market_maker.pnl_history,
        "inventory": market_maker.inventory_history,
        "fills": fills,
    }