# Runs the simulation many times to see how the bot performs overall, not just on one lucky or unlucky run.

import numpy as np
import matplotlib.pyplot as plt

from market_sim import run_simulation


def run_many(n_runs=200, n_steps=2000):
    final_pnls = []
    max_drawdowns = []

    for i in range(n_runs):
        # different seed each run, so every session gets a different price path
        results = run_simulation(n_steps=n_steps, seed=i)

        pnl = np.array(results["pnl"])
        # max drawdown: the biggest drop from a running peak in P&L to a later low
        running_peak = np.maximum.accumulate(pnl)
        drawdown = np.max(running_peak - pnl)

        final_pnls.append(pnl[-1])
        max_drawdowns.append(drawdown)

    return np.array(final_pnls), np.array(max_drawdowns)


def print_summary(final_pnls, max_drawdowns):
    print(f"Results across {len(final_pnls)} runs")
    print(f"Average final P&L:   {final_pnls.mean():.2f}")
    print(f"Std dev of P&L:      {final_pnls.std():.2f}")
    print(f"Best run:            {final_pnls.max():.2f}")
    print(f"Worst run:           {final_pnls.min():.2f}")
    print(f"Runs that lost money: {(final_pnls < 0).sum()} / {len(final_pnls)}")
    print(f"Average max drawdown: {max_drawdowns.mean():.2f}")
    print(f"Worst max drawdown:   {max_drawdowns.max():.2f}")


def plot_distribution(final_pnls, filename="pnl_distribution.png"):
    plt.figure(figsize=(8, 5))
    plt.hist(final_pnls, bins=30, color="tab:green", edgecolor="black", alpha=0.8)
    plt.axvline(0, color="black", linewidth=1)  # mark breakeven
    plt.xlabel("Final P&L")
    plt.ylabel("Number of runs")
    plt.title(f"Final P&L across {len(final_pnls)} simulated sessions")
    plt.tight_layout()
    plt.savefig(filename, dpi=150)


if __name__ == "__main__":
    final_pnls, max_drawdowns = run_many(n_runs=200, n_steps=2000)
    print_summary(final_pnls, max_drawdowns)
    plot_distribution(final_pnls)