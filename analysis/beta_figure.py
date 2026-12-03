"""Figure for the capstone report: each monthly run's lead over equal weight against its beta.

    uv run python practice/capstone/beta_figure.py

Reads results.csv and returns/<digest>.parquet in my own ledger and in the course notebooks'
session folders (weeks 4 to 8 and 10). Runs no model. Writes study/figures/beta_figure.png
and prints the table behind it.

The line is what beta alone gives: (beta - 1) x the universe's mean return. A run on the line has
no return of its own; the vertical distance to the line is its alpha.
"""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import polars as pl

REPO = Path(__file__).resolve().parents[1]
FOLDERS = ["study/etfs"] + [f"study/sessions/week-{w}/etfs" for w in ("04", "05", "06", "07", "08", "10")]
BASELINE = "472a65e9"
# The same settings run again under newer code: one trial, drawn once.
REPEATS = {"55cc0c08", "aa99c4b0", "3d5e79e5"}
RISK_RULES = ("stop", "trailing", "drawdown", "position_cap", "volatility_target", "turnover")
NAMED = {
    "472a65e9": "baseline",
    "3b359c14": "gradient boosting",
    "d8003b88": "IPCA, one factor",
    "4fd3fca7": "LightGBM",
    "6d6cad86": "LightGBM, market-adjusted label",
    "e22fd488": "ridge, market-adjusted label",
    "2028a2ac": "4% trailing stop",
}
INK, MUTED, GRID = "#191919", "#666666", "#e6e6e6"
GROUPS = {
    "baseline": ("the baseline", "#191919", "D"),
    "trial": ("data, feature, label, model and portfolio trials", "#257de0", "o"),
    "risk": ("stops and risk rules", "#f47230", "s"),
}


def main() -> None:
    runs: dict[str, tuple[str, str, Path]] = {}
    for folder in FOLDERS:
        with open(REPO / folder / "results.csv") as handle:
            for row in csv.DictReader(handle):
                if row["status"] != "completed" or row.get("scored_on", "validation") == "holdout":
                    continue
                path = REPO / folder / "returns" / f"{row['config']}.parquet"
                if path.exists():
                    runs.setdefault(row["config"], (row["label"], row["decision"], path))

    points = []
    for digest, (label, decision, path) in runs.items():
        frame = pl.read_parquet(path)
        net, market = frame["net_return"].to_numpy(), frame["benchmark_return"].to_numpy()
        if not 79 <= len(net) <= 83 or decision.startswith("cost") or "cost" in label:
            continue  # monthly runs only; a cost reading is the same trades with another bill
        if digest in REPEATS or (decision == "none" and digest != BASELINE):
            continue  # earlier runs of the baseline's own settings
        beta = float(np.cov(net, market, ddof=1)[0, 1] / market.var(ddof=1))
        group = "baseline" if digest == BASELINE else "risk" if any(word in label for word in RISK_RULES) else "trial"
        points.append((beta, float((net - market).mean() * 12), group, label, digest, float(market.mean() * 12)))

    market_per_year = next(p[5] for p in points if p[4] == BASELINE)
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "text.color": INK,
                         "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": MUTED})  # fmt: skip
    figure, axis = plt.subplots(figsize=(8.2, 4.6), dpi=200)
    xs = np.array([0.0, 1.7])
    axis.plot(xs, (xs - 1) * market_per_year * 100, color=MUTED, linewidth=1.2, linestyle=(0, (4, 3)),
              label="what beta alone gives", zorder=1)  # fmt: skip
    axis.axhline(0, color=GRID, linewidth=1, zorder=0)
    for key, (name, color, marker) in GROUPS.items():
        chosen = [p for p in points if p[2] == key]
        axis.scatter([p[0] for p in chosen], [p[1] * 100 for p in chosen], s=46 if key != "baseline" else 70,
                     color=color, marker=marker, edgecolor="white", linewidth=1.2, label=f"{name} ({len(chosen)})",
                     zorder=3)  # fmt: skip
    offsets = {"baseline": (-9, -15), "IPCA, one factor": (-8, 8), "gradient boosting": (-8, 8),
               "LightGBM": (8, -10), "LightGBM, market-adjusted label": (-34, 22),
               "ridge, market-adjusted label": (8, 6), "4% trailing stop": (0, 9)}  # fmt: skip
    for beta, lead, _, _, digest, _ in points:
        if digest in NAMED:
            dx, dy = offsets[NAMED[digest]]
            far = abs(dx) + abs(dy) > 30
            axis.annotate(NAMED[digest], (beta, lead * 100), xytext=(dx, dy), textcoords="offset points",
                          ha="left" if dx >= 0 else "right", fontsize=8.5, color=INK,
                          arrowprops={"arrowstyle": "-", "color": MUTED, "linewidth": 0.7} if far else None)  # fmt: skip
    axis.set_xlabel("beta to the equal-weight universe")
    axis.set_ylabel("net return minus equal weight, % a year")
    axis.set_xlim(0.0, 1.7)
    axis.grid(color=GRID, linewidth=0.6)
    axis.set_axisbelow(True)
    for side in ("top", "right"):
        axis.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        axis.spines[side].set_color(GRID)
    axis.tick_params(length=0)
    axis.legend(loc="upper left", frameon=False, fontsize=8.5, handletextpad=0.6)
    figure.tight_layout()
    out = REPO / "study" / "figures" / "beta_figure.png"
    figure.savefig(out, facecolor="white")
    correlation = float(np.corrcoef([p[0] for p in points], [p[1] for p in points])[0, 1])
    print(f"{len(points)} monthly runs; universe mean return {market_per_year:.2%} a year; "
          f"correlation of beta with the lead over equal weight {correlation:+.2f}")  # fmt: skip
    for beta, lead, group, label, digest, _ in sorted(points):
        print(f"{label:<32}{digest:<10}{group:<9}{beta:>6.2f}{lead:>+9.2%}{lead - (beta - 1) * market_per_year:>+9.2%}")
    print(f"wrote {out.relative_to(REPO)}")


if __name__ == "__main__":
    main()
