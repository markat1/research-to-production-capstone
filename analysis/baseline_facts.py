"""Three facts about a run, read from its saved monthly returns.

    uv run python practice/capstone/baseline_facts.py             the baseline (472a65e9)
    uv run python practice/capstone/baseline_facts.py 589be590    another run, by its digest

Reads study/etfs/returns/<digest>.parquet. Runs no model and writes nothing.
"""

from pathlib import Path
import sys

import numpy as np
import polars as pl

REPO = Path(__file__).resolve().parents[2]
RETURNS = REPO / "study" / "etfs" / "returns"
BASELINE = "472a65e9"


def schedule(frame: pl.DataFrame) -> tuple[int, int]:
    """Periods a year, counted from the dates, and the Newey-West lag compare.py would use."""
    dates = frame["timestamp"].sort()
    span_days = (dates[-1] - dates[0]).total_seconds() / 86_400
    implied = (len(dates) - 1) * 365.25 / span_days
    per_year = min((4, 12, 52, 252), key=lambda rate: abs(rate - implied))
    return per_year, int(4.0 * (len(dates) / 100.0) ** (2.0 / 9.0))


def newey_west_se(x: np.ndarray, lags: int) -> float:
    """Standard error of the mean of x, corrected for autocorrelation up to `lags`."""
    n = len(x)
    d = x - x.mean()
    variance = d @ d / n
    for lag in range(1, lags + 1):
        weight = 1 - lag / (lags + 1)
        variance += 2 * weight * (d[lag:] @ d[:-lag]) / n
    return float(np.sqrt(variance / n))


def main() -> None:
    digest = sys.argv[1] if len(sys.argv) > 1 else BASELINE
    frame = pl.read_parquet(RETURNS / f"{digest}.parquet")
    gross = frame["gross_return"].to_numpy()
    net = frame["net_return"].to_numpy()
    market = frame["benchmark_return"].to_numpy()
    months = len(frame)
    per_year, LAGS = schedule(frame)
    unit = {4: "quarter", 12: "month", 52: "week", 252: "session"}[per_year]

    print(f"{'baseline' if digest == BASELINE else 'run'} {digest}, {months} periods ({per_year} a year), {frame['timestamp'].min():%Y-%m} to {frame['timestamp'].max():%Y-%m}")

    print("\n1. Does the book earn anything before costs?")
    print(f"   gross return per year:        {gross.mean() * per_year:+.2%}")
    print(f"   Newey-West t ({LAGS} lags):        {gross.mean() / newey_west_se(gross, LAGS):+.2f}")
    print(f"   Sharpe gross / net:           {gross.mean() / gross.std(ddof=1) * np.sqrt(per_year):+.2f} / {net.mean() / net.std(ddof=1) * np.sqrt(per_year):+.2f}")
    print(f"   mean turnover per period:     {frame['turnover'].mean():.2f}")
    print(f"   cost per year:                {frame['cost'].mean() * per_year:.2%}")

    print("\n2. How much of it is the market? (equal-weight universe as the market)")
    print(f"   market return per year:       {market.mean() * per_year:+.2%}")
    print(f"   market Sharpe:                {market.mean() / market.std(ddof=1) * np.sqrt(per_year):+.2f}")
    beta = np.cov(net, market, ddof=1)[0, 1] / market.var(ddof=1)
    residual = net - beta * market
    print(f"   beta of the book:             {beta:.2f}")
    print(f"   correlation with the market:  {np.corrcoef(net, market)[0, 1]:.2f}")
    print(f"   alpha per year (net):         {residual.mean() * per_year:+.2%}")
    print(f"   Newey-West t of alpha:        {residual.mean() / newey_west_se(residual, LAGS):+.2f}")

    print("\n3. Does the book beat simply holding the market?")
    active = net - market
    print(f"   book minus market per year:   {active.mean() * per_year:+.2%}")
    print(f"   Newey-West t:                 {active.mean() / newey_west_se(active, LAGS):+.2f}")
    print(f"   periods the book was ahead:   {(active > 0).sum()} of {months}")


if __name__ == "__main__":
    main()
