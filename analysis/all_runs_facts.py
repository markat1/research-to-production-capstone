"""The course's four readings for every run in a study folder, one row per run.

    uv run python practice/capstone/all_runs_facts.py
    uv run python practice/capstone/all_runs_facts.py study/sessions/week-08/etfs

For each completed run with saved returns: its Sharpe, the Sharpe of holding the whole universe
in equal weight over the same periods, the book's beta to that universe, its alpha with a
Newey-West t, and the book minus the universe with a Newey-West t. Sorted by that last t.
Reads results.csv and returns/<digest>.parquet. Runs no model and writes nothing.
"""

import csv
from pathlib import Path
import sys

import numpy as np
import polars as pl

REPO = Path(__file__).resolve().parents[2]


def newey_west_t(x: np.ndarray, lags: int) -> float:
    n = len(x)
    d = x - x.mean()
    variance = d @ d / n
    for lag in range(1, lags + 1):
        variance += 2 * (1 - lag / (lags + 1)) * (d[lag:] @ d[:-lag]) / n
    return float(x.mean() / np.sqrt(variance / n))


def main() -> None:
    folder = REPO / (sys.argv[1] if len(sys.argv) > 1 else "study/etfs")
    labels: dict[str, str] = {}
    with open(folder / "results.csv") as handle:
        for row in csv.DictReader(handle):
            if row["status"] == "completed" and row["config"] and row.get("scored_on", "validation") != "holdout":
                labels.setdefault(row["config"], row["label"])

    rows = []
    for digest, label in labels.items():
        path = folder / "returns" / f"{digest}.parquet"
        if not path.exists():
            continue
        frame = pl.read_parquet(path)
        net = frame["net_return"].to_numpy()
        market = frame["benchmark_return"].to_numpy()
        n = len(net)
        dates = frame["timestamp"].sort()
        implied = (n - 1) * 365.25 / ((dates[-1] - dates[0]).total_seconds() / 86_400)
        per_year = min((4, 12, 52, 252), key=lambda rate: abs(rate - implied))
        lags = int(4.0 * (n / 100.0) ** (2.0 / 9.0))  # the lag compare.py uses
        beta = np.cov(net, market, ddof=1)[0, 1] / market.var(ddof=1)
        rows.append(
            (
                newey_west_t(net - market, lags),
                label,
                digest,
                n,
                net.mean() / net.std(ddof=1) * np.sqrt(per_year),
                market.mean() / market.std(ddof=1) * np.sqrt(per_year),
                beta,
                (net - beta * market).mean() * per_year,
                newey_west_t(net - beta * market, lags),
                (net - market).mean() * per_year,
            )
        )

    print(f"{folder.relative_to(REPO)}: {len(rows)} runs\n")
    print(f"{'run':<24}{'digest':<10}{'n':>4}{'Sharpe':>8}{'market':>8}{'beta':>6}{'alpha/yr':>10}{'t':>7}{'vs market/yr':>14}{'t':>7}")
    for t_active, label, digest, n, sharpe, market_sharpe, beta, alpha, t_alpha, active in sorted(rows, reverse=True):
        print(f"{label:<24}{digest:<10}{n:>4}{sharpe:>+8.2f}{market_sharpe:>+8.2f}{beta:>6.2f}{alpha:>+10.2%}{t_alpha:>+7.2f}{active:>+14.2%}{t_active:>+7.2f}")
    print("\nSharpe: the run's own net Sharpe. market: equal weight in the universe over the same periods.")
    print("alpha: what is left after the market's part (beta x market). vs market: the run minus the market.")
    print("A t below 2 in absolute value means these periods cannot tell the number from zero.")


if __name__ == "__main__":
    main()
