# ETF rotation: what the record supports

**Capstone, ML4T Research to Production, cohort 2. Mark, December 2026.**

The runs behind this report are in my repository <https://github.com/markat1/research-to-production-capstone>. It holds only my own files: the ledger with its configurations and return series (`ledger/`), my weekly memos (`memos/`) and my experiment files (`experiments/`); the `README.md` there says what is where.

Case: `cases/etfs`, a monthly rotation across 100 ETFs. Baseline: ridge regression on three features, the top ten funds in equal weight, long only, 10 bp per leg; digest `472a65e9`, net development Sharpe ratio 0.33 over 81 months (January 2017 to September 2023). **Conclusion: revise.**

Two rules run through the report: I never report a difference without its uncertainty, and I change one decision at a time, written down before the run.

## 1. Findings

**1. The strategy does not beat holding everything.** It ranks 100 ETFs every month with a ridge model and buys the top ten in equal weight. Over 81 months it earned a Sharpe ratio of 0.33 after costs; holding all 100 funds in equal weight earned 0.48. It was ahead in 34 of the 81 months. The difference is not statistically reliable (t -0.42), but it points the wrong way.

**2. The model does not rank the funds.** The rank correlation between forecasts and outcomes is about zero (the course measures -0.002 over 82 decisions). The book's beta to the equal-weight universe is 0.78, and once the market's part is taken out the alpha is -0.35% a year (t -0.08). What the strategy earns comes from holding funds that move with the market, not from choosing the right ones. Even its return before costs, 6.0% a year, cannot be told apart from zero (t 1.07).

**3. Cost is not the problem.** Raising the cost from 10 to 25 bp per trade lowers the Sharpe ratio to 0.24, and removing it raises it to 0.40. Those differences are certain (t about 14) only because they are arithmetic: the same trades with a different bill. Even with free trading the book stays below equal weight. The break-even cost is 62 bp against the 10 I pay, with an interval that includes zero. The open question is the edge, not the cost.

**4. What my trials moved was mostly market risk.** I ran 36 trials, each changing one decision, and read every one against equal weight. The runs furthest ahead all carry a beta above 1: gradient boosting 1.17, one-factor IPCA 1.54, the longer label 1.12, LightGBM up to 1.22. For IPCA the lead is 4.7% a year and the alpha 1.0%. The stops and risk rules go the other way: beta 0.3 to 0.6, and in a rising market they all trail. A trial looked better when it took more market risk and worse when it took less. No run beats equal weight in a way the data can see (largest t 1.27), and no alpha separates from zero (largest t 0.98). When I took the market out of the label, the ridge book moved into Treasury bills and short bonds (beta 0.31) and failed its conditions, while gradient boosting on the same label brought its beta from 1.22 to 1.03 with no loss of return (paired t -0.02).

**5. One pattern held: tight trailing stops cut the worst months.** The trailing stop is the only decision with a dose response the data can see. Loosening it from 4% to 5% makes the average of the worst months 0.8 points worse, and from 5% to 8% another 2.2 points; at the larger step the difference survives scaling both books to the same volatility. Two caveats: the book then holds about a third of the market's risk (beta 0.31) and its return after beta cannot be told apart from zero, and the backtest assumes a stop fills at its level, which daily data cannot check.

**How confident I am.** I believe the baseline has no measurable edge over holding the universe, and that the differences between my trials are differences in market exposure. I am confident in the first: every reading points the same way and the course's numbers match mine. I am less sure of the second as a general statement: it rests on 81 months of one rising market and on one change at a time. No trial clears Holm at 5% over the family, so the holdout stays sealed and I have not looked at it.

## 2. Sensitivity ranking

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

All 35 monthly trials are marked. A ranking of means that all lie inside the noise is not a ranking of decisions: the median smallest detectable difference is 0.7% a month, about 8% a year, against a strategy that earns 5%. The only comparisons that separate are the cost readings, which are arithmetic. The weekly baseline is a reference at another frequency and is read in section 5.

## 3. Robustness inventory

**Sign by year.** The 24-month LSTM and the one-factor IPCA help in 7 of 7 years, the 8% trailing stop in 0 of 7. The longer trend window flips sign from year to year, and for both turnover limits one year, 2019, carries the gain.

**A decision at several values.** The trailing stop's tail worsens at each step from 4% to 5% to 8%. The turnover limit has no such pattern (+0.24 at 25%, +0.09 at 10%), and four fifths of its gain is still there at zero cost, so it is not a cost saving.

**Pairs differing by one thing.** The LSTM reading 12 months against one row: t 0.94; 24 against 12: t 0.17. The ordered history adds nothing the data can see. The networks against gradient boosting: t -0.83 and -1.89. Two settings of gradient boosting give 0.62 and 0.47 (t -0.80), a wider gap than between gradient boosting and the LSTM, so my best t of 1.86 belongs to one setting. IPCA with three factors against one reaches t -2.02, one of eleven pairs read after seeing the numbers: a lead, not a result, and much of it is beta.

**Limits of the record.** All networks ran on one seed, and the LSTM gave 0.55 on my machine and 0.48 in the course's output. Every trial changes one decision; no combination was run. The case does not apply the point-in-time eligibility rule (applying it moves the baseline from 0.334 to 0.274, t 0.55) and the panel is survivorship-biased.

## 4. Holdout

**The condition**, written on 4 October 2026 before the correction was run: the holdout opens only for a variant that beats the baseline at 5% under Holm over every trial in the family and has a deflated Sharpe probability of at least 0.95; otherwise it stays sealed.

**The count.** 87 rows, 85 completed runs, 39 distinct configurations and 36 trials. A baseline, a cost reading and a repeat are not trials; three settings were run twice after a code change and count once. The trials are near-copies: median pairwise correlation 0.84, effective rank 2.4.

**The readings.** The Bonferroni bar at 36 trials is 0.0014. The smallest one-sided paired p is 0.031 (t 1.86), and the Holm-adjusted p is 1.000. The best trial's deflated Sharpe probability is 0.22 against sampling noise at the trial count, 0.91 at the effective count and close to 1.00 against the trials' own scatter. I had not named the variance; on Stefan Jansen's advice I read sampling noise at the effective count, recorded with its date in a note beside the unchanged condition.

**The outcome.** No variant clears the condition. The holdout is sealed and I have not read it. (The course's notebook opened the course's baseline on the holdout; that reading is not part of this study.)

**Conclusion: revise.** I would not deploy the baseline, but the record names specific changes to try, and I am working through them in a stated order.

## 5. Next question

Is there anything beyond beta in this panel? I ask it one decision at a time, in the order Stefan Jansen suggested, with ridge and gradient boosting only and settings fixed in advance.

**Step 1, a label with the market taken out** (forward return minus the fund's trailing beta times the universe's forward return), with three conditions written before each run.

- *Ridge:* failed. Alpha -1.0% a year (t -0.49), paired t against the baseline -0.83. The book moved into Treasury bills and short bonds (beta 0.31): for a linear model with volatility as a feature, the label replaced a reward for high beta with a reward for low beta.
- *LightGBM, against LightGBM on the raw label:* passed. Beta 1.22 to 1.03, alpha +0.7% to +1.9% a year (t 0.71), mean return unchanged (paired t -0.02). The IC against its own label is +0.024 (t 1.42), the highest in the record, and it holds risky funds, not bonds. Nothing separates from zero: 2017 carries much of the Sharpe, turnover doubled, and it is the best of 36.

**Step 2, a weekly reference** (five-session label): 362 periods instead of 81. Net Sharpe 0.50 against 0.59 for equal weight on the same weeks, alpha +0.5% a year (t 0.13). Not an improvement, but the reference later weekly comparisons need.

**Next:** the two steps together, now that each has been read alone. LightGBM on the market-adjusted label, decided weekly, against a weekly LightGBM reference, with the conditions written first: beta near 1, alpha after beta positive, IC positive, and gross read against net because turnover is already high.

## 6. Deployment plan

For the baseline as a frozen reference, with no holdout claim.

| Topic | One line | Source |
|---|---|---|
| Broker and platform | Interactive Brokers, the course's default, because the route must send a market-on-open order (the backtest fills at the open of the session after the decision). Capital assumed: above about $5,717, so that ten equal positions can be held in whole shares and no fractional-share precision has to be carried through to the orders; far below $179,040, where the least liquid fund reaches 1% of its average daily volume | week 10 slides 24-28; live session 18 November (0:43:24) |
| Order lifecycle | state machine with terminal states; client order id derived from the intent (strategy, date, fund, side), journal before sending, query before resending; a fill before its acknowledgement is accepted; reconcile with the venue before every decision and stop on any unexplained difference | week 10 notebook cell 76; slides 35–37 |
| Parity tests that block go-live | compare every boundary in causal order (observations, features, predictions, targets, orders) on the same inputs, every cycle; anything that can change the held set stops the release; a share of lot rounding warns under a stated tolerance; fills are execution evidence, outside parity | week 10 slides 39–45 |
| Phasing and what reverts a step | shadow (no capital, 3 clean cycles), canary (10%, 2 clean cycles), full scale; revert one phase at once on failed parity, failed reconciliation or an unhealthy risk control; rollback tested before the first promotion; no phase tests performance (a 0.22 Sharpe shortfall needs 160 years of monthly returns) | week 10 slides 47–51; notebook cells 134–138 |
| Rolling metrics and thresholds | one metric per failure layer, each with an owner (me) and a response: data (age and completeness of the prices for all 100 funds on the decision day: a blocking gate, critical at once), model (rolling IC, read with the caveat that this baseline's mean IC is -0.002 and chance alone moves a 20-decision average by about 0.065, so a steady IC confirms nothing here), portfolio (gross exposure against its reference range, and the number of holdings against the target of ten), execution (realized cost per rebalance against 10 bp per leg), risk (drawdown depth, and rolling net Sharpe read beside the cost metric, because a cost rise moves it too). Live metrics and their reference are computed the same way. Boundaries are directional quantiles of a fixed reference period, frozen before go-live, with a minimum evidence count and a persistence rule; states are insufficient data, normal, watch, warning, critical. Stated limit, measured by the course on this case's own 81 monthly returns: a 20-month rolling Sharpe has a standard error of 0.78 against a strategy Sharpe of 0.33, so a critical tier at the reference 2% quantile fires in 40% of 40-month periods with no change and in 54% after the Sharpe falls to zero; a boundary set for 5% false alarms catches a fall to zero one time in ten, and a collapse to -1.5 in 82% of periods but after a median of 20 months and a 38% loss. Detecting a fall from 0.33 to zero with 80% power would take 668 monthly returns, about 56 years. So the rolling statistics can catch a collapse late and cannot confirm a slow loss of edge; between rebalances I rely on the integrity gate and the cost check, and the level that must trigger protection is set by loss in the kill switch below, not by a reference quantile | week 11, unit "The Rolling Metric Set and Alert Thresholds" (version of 18 October, slides 4, 5, 9, 11, 12; re-recorded version seen 27 November, slides 3 to 11) |
| Drift detectors | a validation gate first (schema, units, joins, nulls); then data drift on the three features with PSI on fixed reference bins (alert above 0.2) and a Kolmogorov-Smirnov distance, with the false-alarm rate measured on the serially dependent features before any boundary is frozen; feature-use drift as the change in the ridge's contribution profile on one fixed model; concept drift as the fall in the forecast-outcome rank correlation, which stays `PENDING` until the 21-session label resolves and is not measurable for this baseline at all, because its reference correlation is about zero (-0.0017, t -0.05). A detector narrows the next check; it does not choose an action | week 11, unit "Drift: Data, Feature, and Concept Detectors" (slides 5, 6, 11, 12, 15) |
| Retrain trigger | an ordered rule, first match decides: a data or execution integrity failure or a hard risk breach means pause; missing or unresolved outcomes mean investigate; drift with stable performance, or decay with no diagnosed mechanism, means investigate; retrain only when decay is diagnosed as a changed feature-outcome relation on a valid stream with enough recent labels, and then retraining means building a candidate and evaluating it in shadow while the incumbent stays in place. For this book the scheduled refit is the yearly walk-forward fit; nothing else triggers one | week 11, unit "Retrain-vs-Pause Triggers" (slides 4, 5, 9, 10, 13) |
| Circuit breakers | runtime controls that act before a diagnosis, at the narrowest scope: order (reject an order whose quantity exceeds the expected rebalance, whose price is invalid or whose intent is a duplicate), strategy (block new orders when required data are stale or incomplete on the decision day), system (fail closed when the feed, the broker session or the account state at start-up cannot be trusted). Closed, open, half-open: a timeout allows one bounded probe and only cause-specific checks close the breaker. A manual override needs my name, the accepted risk, the scope, an expiry and a reason. This is separate from the kill switch below, which is calibrated on the strategy | week 11, unit "Circuit Breakers" (slides 2 to 5) |
| Kill switch: level and action | my rule from week 8 (`analysis/kill_switch.json`): trigger, a daily shadow return below -3.75% at the close; confirmation, one completed close; action, flatten at the next open and stay out at least 5 sessions; authority, me, automatic, any override written down; resume after 5 sessions out and no daily loss of 1.875% or more in the last 5. The course's own reading sets the level from the strategy's resampled one-year drawdowns (5% quantile, 19.4%) | week 8 slide 52; `cases/etfs/experiments/mark_week08_stress_killswitch.toml` |
