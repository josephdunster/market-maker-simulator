# Market Maker Simulator

A market-making bot that quotes bid/ask prices on a random-walk asset and manages its own inventory risk.

## Files

- `market_sim.py` — the core simulation (fair value process, market maker, noise trader).
- `run_simulation.py` — runs one session and plots the results.
- `run_many_simulations.py` — runs the simulation many times and shows the spread of outcomes.

## Setup

```bash
pip install numpy matplotlib
```

## Usage

Run one session:

```bash
python run_simulation.py
```

Prints a summary (P&L, trades, inventory) and saves `phase0_session.png`.

Run many sessions:

```bash
python run_many_simulations.py
```

Prints stats across all runs and saves `pnl_distribution.png`.

## Changing parameters

Both scripts call `run_simulation()` from `market_sim.py`, which takes:

- `n_steps` — length of the session
- `seed` — set a number for a reproducible run, or `None` for a random one

Other settings (spread, skew, volatility, trade probability) can be changed where `MarketMaker`, `FairValue`, and `NoiseTrader` are created inside `run_simulation()`.