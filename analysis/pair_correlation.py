"""How alike are two runs, month by month, and what would an equal blend of them look like?

    uv run python practice/capstone/pair_correlation.py 3b359c14 6d192fa8

Takes two digests from study/etfs/returns. Reads saved returns only; runs no model, writes nothing.
The blend is half of each run's monthly net return: a reading of what averaging two books would
have given, not a run of an ensemble model.
"""

from pathlib import Path
import sys

import numpy as np
import polars as pl

REPO = Path(__file__).resolve().parents[2]
RETURNS = REPO / "study" / "etfs" / "returns"


def sharpe(x: np.ndarray) -> float:
    return float(x.mean() / x.std(ddof=1) * np.sqrt(12))


def main() -> None:
    first, second = sys.argv[1], sys.argv[2]
    a = pl.read_parquet(RETURNS / f"{first}.parquet").select("timestamp", a="net_return", market="benchmark_return")
    b = pl.read_parquet(RETURNS / f"{second}.parquet").select("timestamp", b="net_return")
    both = a.join(b, on="timestamp").sort("timestamp")
    x, y, market = both["a"].to_numpy(), both["b"].to_numpy(), both["market"].to_numpy()
    blend = (x + y) / 2
    rho = float(np.corrcoef(x, y)[0, 1])
    rho_active = float(np.corrcoef(x - market, y - market)[0, 1])

    print(f"{first} and {second}, {both.height} shared months")
    print(f"  correlation of the two return series:         {rho:+.2f}")
    print(f"  correlation after taking the market out:      {rho_active:+.2f}")
    print(f"  variance left by an equal blend, (1 + rho)/2:  {(1 + rho) / 2:.2f} of one run's")
    print(f"  Sharpe: {first} {sharpe(x):+.2f}   {second} {sharpe(y):+.2f}   equal blend {sharpe(blend):+.2f}   market {sharpe(market):+.2f}")
    print(f"  volatility a year: {x.std(ddof=1) * np.sqrt(12):.1%}   {y.std(ddof=1) * np.sqrt(12):.1%}   blend {blend.std(ddof=1) * np.sqrt(12):.1%}")


if __name__ == "__main__":
    main()
