# Sensitivity ranking: every comparison

The full table behind section 1.1 of [`capstone_report.md`](capstone_report.md).

## Summary by decision

| Decision (trials) | What I changed | Change in net Sharpe | Largest paired t |
|---|---|---|---|
| How prices are measured (1) | close to close instead of open to open | +0.14 | +0.61 |
| What the model predicts (4) | a 63-session horizon instead of 21, held a month or a quarter; a return with the market's part taken out, with two models | -0.18 to +0.19 | +1.29 |
| What the model sees (4) | a one-year trend instead of six months, a one-month volatility instead of three, two added features | -0.16 to +0.13 | +1.07 |
| The model (14) | seven other model families in place of ridge, several at more than one setting; ridge with a heavier penalty | -0.32 to +0.28 | +1.86 |
| What is held (2) | five funds instead of ten; weights by inverse volatility | +0.11 and +0.11 | +1.16 |
| Risk rules (10) | stop losses, trailing stops, a turnover limit, a position cap, a volatility target, a drawdown brake | -0.31 to +0.24 | -1.98 |
| How often to decide (1) | every week instead of every month | not comparable: 362 weeks against 81 months | |

## Every comparison

Every decision I varied, grouped by the stage where it is made and ordered by the size of the change in the objective. Each row is `compare.py <baseline> <run>`: a paired comparison on the periods both runs cover, with a Newey-West t. Mean difference and smallest detectable difference are per period, in basis points. † marks |t| below 2. Where two runs cover different periods, the objective change is the one on the shared periods.

**Data (01_observations / price convention)**

| Run | What changed | Objective change | Mean diff / period | NW t | Smallest detectable / period | Separates? | Years helped | Tail (risk rules) |
|---|---|---|---|---|---|---|---|---|
| `close_to_close` `0a2ca490` | labels.price_column: open -> close | +0.1425 | +23.2 bp | +0.61 † | 107 bp | no | 5 of 7 |  |

**Labels (02_labels)**

| Run | What changed | Objective change | Mean diff / period | NW t | Smallest detectable / period | Separates? | Years helped | Tail (risk rules) |
|---|---|---|---|---|---|---|---|---|
| `longer_horizon` `589be590` (n=79 [2 periods only baseline_uge covers, 0 only longer_horizon covers]) | labels.horizon_sessions: 21 -> 63 | +0.1862 on the 79 shared months (+0.2924 on each run's own months) | +43.2 bp | +1.29 † | 94 bp | no | 5 of 7 |  |
| `quarterly_rotation` `27b551df` (n=24 [9 periods of baseline_uge and 1 of quarterly_rotation outside the paired periods]) | diagnostics.periods_per_year: 12 -> 4 ; labels.decision_schedule: month end -> quarter end ; la | +0.0428 on the 24 shared quarters (+0.1509 on each run's own periods) | +142.2 bp | +1.27 † | 314 bp | no | 5 of 6 |  |
| `mark_residual_label` `e22fd488` (trial 34, run 26 November) | labels.market_adjustment: none -> beta (forward return minus trailing 252-session beta times the universe's forward return) | -0.1819 | -32.7 bp | -0.83 † | 110 bp | no | 3 of 7 | CVaR +3.83 pp (2 SE 1.64); at equal vol -1.60 pp (2 SE 1.97) |
| `mark_residual_label_lightgbm` `6d6cad86` (run 28 November; against `lightgbm` `4fd3fca7`, not the ridge baseline) | labels.market_adjustment: none -> beta, with LightGBM at its defaults | +0.0733 | -0.7 bp | -0.02 † | 96 bp | no | 3 of 7 | CVaR +3.76 pp (2 SE 4.20); at equal vol +2.21 pp (2 SE 4.02) |

**Features (03_features)**

| Run | What changed | Objective change | Mean diff / period | NW t | Smallest detectable / period | Separates? | Years helped | Tail (risk rules) |
|---|---|---|---|---|---|---|---|---|
| `vol_21` `0a82e52a` | features.volatility_window: 63 -> 21 ; features -> [ret_126d, sharpe_126d, vol_21d] | -0.1569 | -25.2 bp | -0.69 † | 102 bp | no | 3 of 7 |  |
| `latent_loadings` `aac50086` | features -> [ret_126d, sharpe_126d, vol_63d, pc1_loading, pc2_loading] | +0.1294 | +23.8 bp | +1.07 † | 62 bp | no | 3 of 7 |  |
| `trend_252` `00f1b978` | features.trend_window: 126 -> 252 ; features -> [ret_252d, sharpe_252d, vol_63d] | +0.1081 | +7.0 bp | +0.18 † | 108 bp | no | 4 of 7 |  |
| `market_state` `21d843b6` | features -> [ret_126d, sharpe_126d, vol_63d, corr_spy_tlt_63d] | +0.0382 | +4.4 bp | +0.90 † | 14 bp | no | 4 of 7 |  |

**Model (05_predictions)**

| Run | What changed | Objective change | Mean diff / period | NW t | Smallest detectable / period | Separates? | Years helped | Tail (risk rules) |
|---|---|---|---|---|---|---|---|---|
| `nbeats` `830f9920` | model: ridge -> nbeats | -0.3193 | -39.6 bp | -0.99 † | 111 bp | no | 3 of 7 |  |
| `gradient_boosting` `3b359c14` | model: ridge -> gradient boosting (older code, `code:` line in compare) | +0.2811 | +56.2 bp | +1.86 † | 85 bp | no | 6 of 7 |  |
| `lstm_24` `6d192fa8` | model: ridge -> lstm | +0.2192 | +31.6 bp | +1.86 † | 48 bp | no | 7 of 7 |  |
| `lstm` `b0095d5f` | model: ridge -> lstm | +0.2001 | +29.6 bp | +1.46 † | 57 bp | no | 5 of 7 |  |
| `ipca` `580e1874` | model: ridge -> ipca | -0.1698 | -20.9 bp | -0.81 † | 72 bp | no | 2 of 7 |  |
| `lightgbm_15` `b40a8a5c` | model: ridge -> lightgbm | +0.1643 | +35.0 bp | +1.05 † | 94 bp | no | 5 of 7 |  |
| `ipca_1` `d8003b88` | model: ridge -> ipca | +0.1444 | +54.6 bp | +1.36 † | 113 bp | no | 7 of 7 |  |
| `lightgbm` `4fd3fca7` | model: ridge -> lightgbm | +0.1397 | +34.0 bp | +0.94 † | 102 bp | no | 6 of 7 |  |
| `tabm` `df1bea7a` | model: ridge -> tabm | -0.0495 | +2.7 bp | +0.09 † | 86 bp | no | 4 of 7 |  |
| `lstm_1` `c2946587` | model: ridge -> lstm | -0.0372 | +2.0 bp | +0.07 † | 77 bp | no | 3 of 7 |  |
| `heavier_penalty` `72a27c05` | predictions.alpha: 1.0 -> 25.0 ; features -> [ret_126d, sharpe_126d, vol_63d, corr_spy_tlt_63d] | +0.0350 | +4.1 bp | +0.88 † | 13 bp | no | 3 of 7 |  |
| `cae` `c51bee12` | model: ridge -> cae | -0.0301 | -2.7 bp | -0.12 † | 63 bp | no | 4 of 7 |  |
| `alpha_25` `d6730257` (also stronger_regularization `3d5e79e5`) | predictions.alpha: 1.0 -> 25.0 | +0.0094 | +1.1 bp | +1.48 † | 2 bp | no | 3 of 7 |  |
| `cae_linear` `21136e9f` | model: ridge -> cae | +0.0047 | +9.5 bp | +0.30 † | 89 bp | no | 4 of 7 |  |

**Positions: selection and sizing (06_positions)**

| Run | What changed | Objective change | Mean diff / period | NW t | Smallest detectable / period | Separates? | Years helped | Tail (risk rules) |
|---|---|---|---|---|---|---|---|---|
| `fewer_holdings` `81ec80ac` | positions.holdings: 10 -> 5 | +0.1128 | +29.2 bp | +1.16 † | 71 bp | no | 5 of 7 | CVaR -2.84 pp (2 SE 1.95); at equal vol -0.37 pp (2 SE 1.37) |
| `mark_inverse_volatility` `16db1e41` | positions.weights: equal -> inverse_volatility | +0.1106 | +7.1 bp | +0.41 † | 48 bp | no | 4 of 7 | CVaR +0.84 pp (2 SE 1.27); at equal vol -0.24 pp (2 SE 1.64) |

**Risk rules and exposure (06_positions, 07_backtest)**

| Run | What changed | Objective change | Mean diff / period | NW t | Smallest detectable / period | Separates? | Years helped | Tail (risk rules) |
|---|---|---|---|---|---|---|---|---|
| `trailing_stop` `23b3a6fa` | positions.trailing_stop_pct: 0.0 -> 0.08 | -0.3107 | -39.2 bp | -1.98 † | 55 bp | no | 0 of 7 | CVaR +1.91 pp (2 SE 2.07); at equal vol +0.71 pp (2 SE 2.11) |
| `turnover_limit` `55cc0c08` (also mark_turnover_limit `85019b8d`) | backtest.turnover_limit: 0.0 -> 0.25 | +0.2407 | +29.0 bp | +1.17 † | 69 bp | no | 5 of 7 | CVaR -1.15 pp (2 SE 2.52); at equal vol -1.29 pp (2 SE 2.55) |
| `stop_loss` `36643bb2` (also stop_loss `aa99c4b0`) | positions.stop_loss_pct: 0.0 -> 0.1 | -0.1499 | -19.7 bp | -1.72 † | 32 bp | no | 2 of 7 | CVaR +1.16 pp (2 SE 1.95); at equal vol +0.83 pp (2 SE 1.95) |
| `turnover_0.1` `06e292f9` | backtest.turnover_limit: 0.0 -> 0.1 | +0.0861 | +10.1 bp | +0.32 † | 87 bp | no | 4 of 7 | CVaR -1.67 pp (2 SE 2.99); at equal vol -1.79 pp (2 SE 3.03) |
| `tight_trailing_stop` `2028a2ac` | positions.trailing_stop_pct: 0.0 -> 0.04 | +0.0859 | -8.7 bp | -0.32 † | 75 bp | no | 2 of 7 | CVaR +4.87 pp (2 SE 2.07); at equal vol +2.57 pp (2 SE 2.13) |
| `stop_5` `70acd717` | positions.stop_loss_pct: 0.0 -> 0.05 | -0.0734 | -15.3 bp | -0.93 † | 46 bp | no | 2 of 7 | CVaR +3.32 pp (2 SE 1.87); at equal vol +2.06 pp (2 SE 1.86) |
| `drawdown_brake` `9bdcc6ac` | backtest.drawdown_exposure: 0.0 -> 0.5 ; backtest.drawdown_limit: 0.0 -> 0.1 | -0.0570 | -15.0 bp | -0.84 † | 50 bp | no | 2 of 7 | CVaR +0.99 pp (2 SE 1.69); at equal vol -1.29 pp (2 SE 2.51) |
| `volatility_target` `b92b9c19` | backtest.target_volatility: 0.0 -> 0.1 | -0.0281 | -10.6 bp | -0.87 † | 34 bp | no | 4 of 7 | CVaR +1.48 pp (2 SE 1.23); at equal vol -0.19 pp (2 SE 1.25) |
| `trailing_5` `781d80d5` | positions.trailing_stop_pct: 0.0 -> 0.05 | +0.0154 | -11.4 bp | -0.44 † | 73 bp | no | 2 of 7 | CVaR +4.09 pp (2 SE 2.03); at equal vol +2.03 pp (2 SE 2.07) |
| `position_cap_0.075` `fa7123be` | positions.max_position_weight: 0.0 -> 0.075 | +0.0000 | -10.4 bp | -0.89 † | 33 bp | no | 3 of 7 | CVaR +2.20 pp (2 SE 0.50); at equal vol +0.00 pp (2 SE 0.00) |

**Cost assumption (07_backtest): sensitivity readings, not trials**

| Run | What changed | Objective change | Mean diff / period | NW t | Smallest detectable / period | Separates? | Years helped | Tail (risk rules) |
|---|---|---|---|---|---|---|---|---|
| `turnover_25_zero_cost` `67daf127` | backtest.cost_per_leg_bps: 10.0 -> 0.0 ; backtest.turnover_limit: 0.0 -> 0.25 | +0.2610 | +31.5 bp | +1.27 † | 69 bp | no | 6 of 7 |  |
| `expensive_execution` `3837b14a` (also costly `19fc94b2`) | backtest.cost_per_leg_bps: 10.0 -> 25.0 | -0.0971 | -12.1 bp | -14.26 | 2 bp | yes | 0 of 7 |  |
| `zero_cost` `e8d7cfec` | backtest.cost_per_leg_bps: 10.0 -> 0.0 | +0.0645 | +8.1 bp | +14.28 | 2 bp | yes | 7 of 7 |  |

All 35 monthly trials are marked. A ranking of means that all lie inside the noise is not a ranking of decisions: the median smallest detectable difference is 0.7% a month, about 8% a year, against a strategy that earns 5%. The only comparisons that separate are the cost readings, which are arithmetic. The weekly baseline is a reference at another frequency and is read in section 4 of the report.
