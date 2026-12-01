# My additions to the course's cases/etfs/06_positions.py
# Inverse-volatility weights (17 October 2026) as a second rule beside equal weight in target_weights. Default "equal" is unchanged.
# Only the lines I added are shown, grouped by where they sit in my copy of the file;
# the course's own code is not reproduced here.


# --- added at line 5 ---
Reads   study/etfs/05_predictions.parquet, 03_features.parquet, 02_labels.parquet, 01_observations.parquet,

# --- added at line 35 ---
# "equal" or "inverse_volatility" (1 / vol_63d from stage 3); see `target_weights`.

# --- added at line 49 ---
FEATURES = artifact("03_features")

# --- added at line 60 ---
    """Hold the HOLDINGS highest-scoring funds, weighted by the WEIGHTS rule.

    "equal" divides GROSS_EXPOSURE evenly. "inverse_volatility" divides it in proportion to
    1 / vol_63d, the 63-session volatility stage 3 computed with data up to the decision date.
    """

# --- added at line 67 ---
    held = date_rows.sort(["prediction", "entity_id"], descending=[True, False]).head(HOLDINGS)
    if WEIGHTS == "equal":
        weight = pl.lit(GROSS_EXPOSURE / held.height)
    elif WEIGHTS == "inverse_volatility":
        risk = pl.read_parquet(FEATURES, columns=["timestamp", "entity_id", "vol_63d"])
        held = held.join(risk, on=["timestamp", "entity_id"], how="left")
        if held["vol_63d"].null_count() or (held["vol_63d"] <= 0).any():
            raise ValueError("inverse_volatility needs a positive vol_63d for every held fund")
        weight = GROSS_EXPOSURE * (1.0 / pl.col("vol_63d")) / (1.0 / pl.col("vol_63d")).sum()
    else:
        raise ValueError(f"[positions] weights = {WEIGHTS!r}: no weighting rule by that name")
    held = held.with_columns(weight.alias("target_weight"))

# --- added at line 80 ---
        held = held.with_columns(pl.col("target_weight").clip(upper_bound=MAX_POSITION_WEIGHT))

# --- added at line 82 ---
        held.select("entity_id", "target_weight"), on="entity_id", how="left"
