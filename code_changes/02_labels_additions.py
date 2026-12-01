# My additions to the course's cases/etfs/02_labels.py
# The market-adjusted label (26 November 2026): two decisions, a trailing-beta function and the adjustment applied in main(). Default "none" leaves the label unchanged.
# Only the lines I added are shown, grouped by where they sit in my copy of the file;
# the course's own code is not reproduced here.


# --- added at line 20 ---
import numpy as np

# --- added at line 46 ---
# Whether the label keeps the market's part of the return. "none" is the raw forward return.
# "beta" subtracts each fund's trailing beta times the universe's forward return over the same
# horizon, so a fund is no longer rewarded for simply moving more than the market does.
# (Added 26 Nov 2026 for cases/etfs/experiments/mark_residual_label.toml; "none" changes nothing.)
MARKET_ADJUSTMENT = decide("market_adjustment", "none")
# Sessions of daily close-to-close returns the trailing beta is estimated on, ending at the
# decision. Read only when market_adjustment is "beta".
BETA_WINDOW_SESSIONS = decide("beta_window_sessions", 252)
LABEL_ID = f"fwd_{PRICE_COLUMN}_to_{PRICE_COLUMN}_{HORIZON_SESSIONS}d" + (
    "" if MARKET_ADJUSTMENT == "none" else f"_minus_beta{BETA_WINDOW_SESSIONS}"
)

# --- added at line 150 ---
def trailing_betas(observations: pl.DataFrame) -> pl.DataFrame:
    """Each fund's beta to the equal-weight universe, from daily returns up to each session.

    A daily return is close to close and exists only where the fund traded on two consecutive
    sessions. The universe return of a session is the mean over the funds with a return that
    day. The beta at a session uses the BETA_WINDOW_SESSIONS sessions ending at it, counted on
    the session calendar and not on the fund's rows, and needs returns on two thirds of them.
    Nothing after the session enters, so the beta is known when the decision is made.
    """
    daily = (
        observations.sort("entity_id", "session")
        .with_columns(
            (pl.col("close") / pl.col("close").shift(1).over("entity_id") - 1.0).alias("ret"),
            (pl.col("session") - pl.col("session").shift(1).over("entity_id")).alias("_step"),
        )
        .filter(pl.col("_step") == 1)
        .select("entity_id", "session", "ret")
    )
    entities = daily.get_column("entity_id").unique().sort().to_list()
    column_of = {entity: index for index, entity in enumerate(entities)}
    first = int(observations.get_column("session").min())
    sessions = int(observations.get_column("session").max()) - first + 1
    fund = np.full((sessions, len(entities)), np.nan)
    rows = daily.get_column("session").to_numpy() - first
    columns = np.array([column_of[entity] for entity in daily.get_column("entity_id").to_list()])
    fund[rows, columns] = daily.get_column("ret").to_numpy()
    traded = np.isfinite(fund)
    with np.errstate(invalid="ignore", divide="ignore"):
        # A session with no returns at all (the first one) stays missing.
        market = np.where(traded, fund, 0.0).sum(axis=1) / traded.sum(axis=1)
    have = np.isfinite(fund) & np.isfinite(market)[:, None]
    x = np.where(have, fund, 0.0)
    y = np.where(have, market[:, None], 0.0)

    def window_sum(values: np.ndarray) -> np.ndarray:
        total = np.cumsum(values, axis=0)
        shifted = np.zeros_like(total)
        shifted[BETA_WINDOW_SESSIONS:] = total[:-BETA_WINDOW_SESSIONS]
        return total - shifted

    count = window_sum(have.astype(float))
    with np.errstate(invalid="ignore", divide="ignore"):
        mean_x, mean_y = window_sum(x) / count, window_sum(y) / count
        covariance = window_sum(x * y) / count - mean_x * mean_y
        variance = window_sum(y * y) / count - mean_y * mean_y
        beta = np.where(
            (count >= 2 * BETA_WINDOW_SESSIONS / 3) & (variance > 0), covariance / variance, np.nan
        )
    return pl.DataFrame(
        {
            "session": np.repeat(np.arange(sessions) + first, len(entities)),
            "entity_id": entities * sessions,
            "beta": beta.reshape(-1),
        }
    ).filter(pl.col("beta").is_finite())


def without_the_market(frame: pl.DataFrame, observations: pl.DataFrame) -> pl.DataFrame:
    """The label minus the fund's trailing beta times the universe's forward return.

    The universe's forward return at a decision is the mean of the raw labels of that decision:
    what every fund with a label earned over the same horizon, in equal weight. A fund with no
    beta yet keeps its row with an empty label, like any other label that cannot be computed:
    stage 6 can still rank it, stage 5 does not learn from it, and stage 8 does not score it.
    Entry and exit times and prices are untouched, so what a position earns is unchanged.
    """
    if MARKET_ADJUSTMENT != "beta":
        raise ValueError(f"market_adjustment is {MARKET_ADJUSTMENT!r}; it is 'none' or 'beta'")
    session_of = observations.select("timestamp", "entity_id", "session")
    return (
        frame.join(session_of, on=["timestamp", "entity_id"], how="left")
        .join(trailing_betas(observations), on=["session", "entity_id"], how="left")
        .with_columns(pl.col("label_value").mean().over("timestamp").alias("_universe"))
        .with_columns(
            (pl.col("label_value") - pl.col("beta") * pl.col("_universe")).alias("label_value")
        )
        .select(frame.columns)
        .sort(["timestamp", "entity_id"])
    )



# --- added at line 246 ---
    if MARKET_ADJUSTMENT != "none":
        # Applied after the check above, which is about the raw return counting rows across a
        # gap. The adjustment is cross-sectional by design: deleting a fund's row moves the
        # universe's return and so every label of that decision, which that check would flag.
        frame = without_the_market(frame, observations)
        no_duplicate_keys(frame, "labels")
