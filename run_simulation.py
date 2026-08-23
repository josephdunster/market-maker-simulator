# Runs one session of the market-making simulation and plots the results.

import numpy as np
import matplotlib.pyplot as plt

from market_sim import run_simulation


def print_summary(results):
    pnl = np.array(results["pnl"])
    inventory = np.array(results["inventory"])

    # max drawdown: the biggest drop from a running peak in P&L to a later low
    running_peak = np.maximum.accumulate(pnl)
    max_drawdown = np.max(running_peak - pnl)

    print("Simulation summary")
    print(f"Number of steps:     {len(pnl)}")
    print(f"Number of trades:    {len(results['fills'])}")
    print(f"Final P&L:           {pnl[-1]:.2f}")
    print(f"Max drawdown:        {max_drawdown:.2f}")
    print(f"Average inventory: {np.mean(np.abs(inventory)):.2f}")
    print(f"Max inventory:     {np.max(np.abs(inventory)):.2f}")


def plot_results(results, filename="phase0_session.png"):
    fig, axes = plt.subplots(3, 1, figsize=(10, 9), sharex=True)

    axes[0].plot(results["fair_value"], label="True fair value")
    axes[0].plot(results["mid_quote"], label="Market maker's mid quote", alpha=0.8)
    axes[0].set_ylabel("Price")
    axes[0].set_title("Fair value vs. market maker's quote")
    axes[0].legend()

    axes[1].plot(results["pnl"], color="green")
    axes[1].axhline(0, color="black", linewidth=0.5)
    axes[1].set_ylabel("P&L")
    axes[1].set_title("Profit and loss over time")

    axes[2].plot(results["inventory"], color="orange")
    axes[2].axhline(0, color="black", linewidth=0.5)
    axes[2].set_ylabel("Inventory")
    axes[2].set_xlabel("Step")
    axes[2].set_title("Inventory over time")

    fig.tight_layout()
    fig.savefig(filename, dpi=150)

if __name__ == "__main__":
    results = run_simulation(n_steps=2000, seed=None)
    print_summary(results)
    plot_results(results)