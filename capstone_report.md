# ETF rotation: what the record supports

**Capstone, ML4T Research to Production, cohort 2. Mark, December 2026.**

**Repository:** <https://github.com/markat1/research-to-production-capstone>

The repository holds the baseline stage by stage, the sensitivity ranking with every detail of each comparison, the ledger with every run's configuration and returns, the weekly memos and the experiment files. The [README](https://github.com/markat1/research-to-production-capstone#readme) says what is where.

## Case and baseline

**Case.** This case tests a monthly ETF rotation strategy. Every month a model ranks 100 exchange-traded funds by forecast return, and the ten highest-ranked are held until the next month.

**Baseline.** A ridge regression ranks the funds from three signals: six-month trend, six-month Sharpe ratio and three-month volatility. The ten highest-ranked funds are held in equal weight, long only, at a cost of 10 bp per leg. From January 2017 to September 2023, 81 months, its net Sharpe ratio is 0.33.

**Data.** Daily prices and volume for 100 ETFs from January 2006 to December 2025, from the course's frozen data release. The holdout, from January 2024, is sealed.

**Why ridge stays as the baseline.** I compared seven other models with ridge on the same 81 months, month by month. Their Sharpe ratios range from 0.01 to 0.62, against 0.33 for ridge. The largest difference, gradient boosting's, is 0.56% a month, and a difference had to be about 0.85% a month before 81 months could detect it. No paired t reaches 2. Because no difference is statistically significant, the simplest model stays.

## 1. Findings: can the baseline be improved, and what did my trials move?

I changed one thing at a time, ran the strategy again on the same 81 months, and measured the difference from the baseline. Each result decided the next change.

##### First: how returns are measured

I began with the most basic choice, the prices returns are measured from. Close to close gives 0.48 against 0.33, but the paired t is 0.61. I kept open to open, the first price the strategy can trade at, and moved on to what the model is given.

##### Then: what the model sees

If the prices were not the issue, the signals might be. A one-year trend gives 0.44 (t 0.18), a one-month volatility 0.18 (t -0.69), and two added signals +0.13 and +0.04 (t 1.07 and 0.90). None is significant. This gave me a rule: a higher Sharpe ratio with a t near zero is a different strategy, not a measured improvement. What the model sees moved nothing, so I turned to what it is asked to predict.

##### Then: what the model is asked to predict

Signals are only as useful as the target they explain, so I lengthened the horizon from 21 sessions to 63. That run ends at 0.63, the highest number in my record, but on the 79 months both runs share the difference is +0.19 (t 1.29). A second rule followed: read every comparison on the shared periods. Neither inputs nor target had made a significant difference, which left the model.

##### Then: the model itself

Seven other models against ridge, as described above: no significant difference. Every part of the forecast had now been changed without a reliable gain, so I turned to what is done with the forecast.

##### Then: what is held, and the risk rules

Five funds instead of ten gives +0.11 (t 1.16) with worse worst months: concentration, not a better strategy. None of ten risk rules changes the mean return significantly. A 25% turnover limit gains most (+0.24, t 1.17), but four fifths of the gain remains at zero cost, so it is not a cost saving.

Every stage had now been tried. No paired t reaches 2, and corrected for 36 trials the smallest p (0.031) is far from the bar (0.0014); the ranking is at the end of this report. That raised the next question: if not skill, what had the trials moved?

#### What I checked next

A higher Sharpe ratio does not say where it comes from, so I read every run against holding all 100 funds in equal weight, with its beta and alpha. Equal weight earned 0.48, more than the baseline's 0.33. The baseline's forecasts do not rank the funds: their rank correlation with outcomes is -0.002, its beta 0.78 and its alpha -0.35% a year.

#### What I found

The trials mostly moved market risk. Across all 35 monthly runs, the correlation between a run's beta and its lead over equal weight is +0.67. The six runs furthest ahead all carry a beta above 1, led by gradient boosting at 1.17 and one-factor IPCA at 1.54, and the stops, at 0.3 to 0.7, all trail. The pattern is not complete: N-BEATS and TabM have a beta above 1 and still trail. No run beats equal weight significantly (largest t 1.27), and no alpha is statistically different from zero (largest t 0.98).

![Figure 1](figures/beta_figure.png)

*Figure 1. Each monthly run's lead over equal weight against its beta. The dashed line is what beta alone gives: beta minus one, times the universe's mean return of 6.9% a year. The distance from a point to the line is the run's alpha.*

### 1.1 Is there anything beyond the market?

If the raw label rewards funds that move more than the market, the label should change. I wrote one with the market's part taken out and ran it with ridge and with gradient boosting, with conditions stated first. With ridge the book moved into Treasury bills and short bonds (beta 0.31) and failed. With gradient boosting the beta came down from 1.22 to 1.03 with no loss of return (paired t -0.02), and it passed. It is a candidate, not a result (section 4).

### 1.2 Is cost the problem?

No. At zero cost the Sharpe ratio is 0.40, still below equal weight's 0.48, and the break-even cost is 62 bp against the 10 I pay. The open question is the edge.

### 1.3 Did anything hold up?

Tight trailing stops cut the worst months, the only effect that grows step by step: loosening the stop from 4% to 5% makes the average of the worst months 0.8 points worse, and from 5% to 8% another 2.2 points, which holds at equal volatility. But the book then carries a third of the market's risk, and the backtest assumes a stop fills at its level, which daily data cannot check.

### 1.4 What I now believe, and how confident I am

I believe the baseline has no measurable edge over holding all the funds: against equal weight its t is -0.42, and its alpha has a t of -0.08. I also believe the differences between my trials are mostly differences in market exposure. Both hold only for what I measured: 81 months in a rising market, one change at a time.

## 2. Robustness inventory

**Sign by year.** The 24-month LSTM and the one-factor IPCA help in 7 of 7 years, the 8% trailing stop in 0 of 7. For both turnover limits one year, 2019, carries the gain.

**A decision at several values.** The trailing stop's effect grows with each step (section 1.3). The turnover limit has no such pattern: +0.24 at 25% and +0.09 at 10%.

**Pairs differing by one thing.** The LSTM with 24 months of history against 12: t 0.17. Two settings of gradient boosting give 0.62 and 0.47 (t -0.80), a wider gap than between gradient boosting and the best network, so my best t of 1.86 belongs to one setting.

**Not tested.** No combination of two changes was run. All networks ran on one seed, and the LSTM gave 0.55 on my machine and 0.48 in the course's output. The case does not apply the point-in-time eligibility rule, the panel is survivorship-biased, and nothing here has been seen in a falling market.

## 3. Holdout

**The condition**, written on 4 October 2026: the holdout opens only for a variant that beats the baseline at 5% under Holm over every trial and has a deflated Sharpe probability of at least 0.95. Otherwise it stays sealed.

**The count.** When the condition was written the family held 15 alternatives. It now holds 87 rows, 85 completed runs, 39 distinct configurations besides baselines and cost readings, and 36 trials. Baselines, cost readings and repeats are not trials; three settings run twice after a code change count once. The trials are near-copies: median pairwise correlation 0.84 and effective rank 2.4, computed on 24 November at 33 trials.

**The readings.** The Bonferroni bar at 36 trials is 0.0014. The smallest one-sided paired p is 0.031 (t 1.86), and the Holm-adjusted p is 1.000. The best trial's deflated Sharpe probability, also computed at 33 trials, is 0.22 against sampling noise at the trial count and 0.91 at the effective count. Both are below 0.95.

**The outcome.** No variant clears the condition, so the holdout is sealed and I have not read it.

**Conclusion: revise.** I would not deploy the baseline, but the record names one change to try next.

## 4. Next question

Is there anything beyond the market's return in this panel?

**Where it stands.** Gradient boosting on the market-adjusted label is the one candidate my record produced (section 1.1): alpha +1.9% a year (t 0.71) and a rank correlation of +0.024 (t 1.42), the highest in the record. Nothing in it is statistically different from zero. The baseline run weekly gives 362 periods instead of 81.

**Next.** The two together: gradient boosting on the market-adjusted label, decided weekly, against a weekly gradient boosting reference. It is the most useful next step because it tests my one candidate on four times as many periods, which is what my comparisons lacked. The conditions are written first: beta near 1, and alpha and rank correlation positive.

## 5. Deployment plan

The strategy has not earned deployment. This is the plan for the baseline, as the specification I would deploy if it had.

**Broker and platform.** Interactive Brokers, because the strategy buys at the next day's open and needs a market-on-open order. Capital: at least about $5,700, so that ten positions can be held in whole shares.

**Order lifecycle.** Every order gets an id derived from what it is for, is written to a journal before it is sent, and is checked against the broker before the next decision. Any unexplained difference stops trading.

**Parity tests that block go-live.** On the same inputs the live system must produce the same signals, forecasts, holdings and orders as the backtest. Any difference that changes the ten funds held stops the release.

**Phasing and what reverts a step.** Three phases: shadow with no money for three clean monthly cycles, 10% of the capital for two, then full size. A failed parity or reconciliation check sends it back one phase.

**Rolling metrics and thresholds.** Five checks every month: the data are complete and fresh, the rank correlation of the forecasts, exposure and number of holdings, realised cost against 10 bp, and drawdown. Thresholds are fixed before go-live. By the course's calculation for this case a 20-month Sharpe ratio has a standard error of 0.78, so it cannot show decay by itself.

**Drift detectors.** Every month the three signals are compared with their reference distribution, and a PSI above the usual 0.2 raises an alert. An alert means look closer; it does not trigger an action.

**Retrain trigger.** The model is refitted once a year, as in the backtest. A data or execution failure pauses trading and never triggers a retrain.

**Circuit breakers.** Automatic stops that act before any diagnosis: reject an order that is too large or a duplicate, block new orders when the data are stale, and shut down if the broker connection or the account state cannot be trusted.

**Kill switch.** My rule from week 8: if the daily return falls below -3.75%, sell everything at the next open and stay out for at least five sessions. Resume after five sessions with no daily loss of 1.875% or more.

## Appendix: sensitivity ranking

Every decision I varied, against the baseline, ordered by the change in net Sharpe. † marks a |t| below 2: the data cannot separate that run from the baseline. `zero_cost`, `expensive_execution` and `turnover_25_zero_cost` are cost readings, not trials. The last column is the change in the worst 5% of months in percentage points, as run and at the baseline's volatility, with twice the standard error in brackets; positive is milder. Baselines: `7a17c97a` for the earlier runs, `472a65e9` for the later ones and `e9f11365` for `latent_loadings`, all with the same settings. Details are in `sensitivity_ranking.md` in the repository.

| Run | Change in net Sharpe | Mean difference per period | Newey-West t | Smallest detectable per period | Separates? | Worst months: as run; at equal volatility |
|---|---|---|---|---|---|---|
| `nbeats` | -0.32 | -39.6 bp | -0.99 † | 111 bp | no |  |
| `trailing_stop` | -0.31 | -39.2 bp | -1.98 † | 55 bp | no | +1.91 (2.07); +0.71 (2.11) |
| `gradient_boosting` | +0.28 | +56.2 bp | +1.86 † | 85 bp | no |  |
| `turnover_25_zero_cost` | +0.26 | +31.5 bp | +1.27 † | 69 bp | no |  |
| `turnover_limit` | +0.24 | +29.0 bp | +1.17 † | 69 bp | no | -1.15 (2.52); -1.29 (2.55) |
| `lstm_24` | +0.22 | +31.6 bp | +1.86 † | 48 bp | no |  |
| `lstm` | +0.20 | +29.6 bp | +1.46 † | 57 bp | no |  |
| `longer_horizon` | +0.19 (on 79 shared months) | +43.2 bp | +1.29 † | 94 bp | no |  |
| `mark_residual_label` | -0.18 | -32.7 bp | -0.83 † | 110 bp | no | +3.83 (1.64); -1.60 (1.97) |
| `ipca` | -0.17 | -20.9 bp | -0.81 † | 72 bp | no |  |
| `lightgbm_15` | +0.16 | +35.0 bp | +1.05 † | 94 bp | no |  |
| `vol_21` | -0.16 | -25.2 bp | -0.69 † | 102 bp | no |  |
| `stop_loss` | -0.15 | -19.7 bp | -1.72 † | 32 bp | no | +1.16 (1.95); +0.83 (1.95) |
| `ipca_1` | +0.14 | +54.6 bp | +1.36 † | 113 bp | no |  |
| `close_to_close` | +0.14 | +23.2 bp | +0.61 † | 107 bp | no |  |
| `lightgbm` | +0.14 | +34.0 bp | +0.94 † | 102 bp | no |  |
| `latent_loadings` | +0.13 | +23.8 bp | +1.07 † | 62 bp | no |  |
| `fewer_holdings` | +0.11 | +29.2 bp | +1.16 † | 71 bp | no | -2.84 (1.95); -0.37 (1.37) |
| `mark_inverse_volatility` | +0.11 | +7.1 bp | +0.41 † | 48 bp | no | +0.84 (1.27); -0.24 (1.64) |
| `trend_252` | +0.11 | +7.0 bp | +0.18 † | 108 bp | no |  |
| `expensive_execution` | -0.10 | -12.1 bp | -14.26 | 2 bp | yes |  |
| `turnover_0.1` | +0.09 | +10.1 bp | +0.32 † | 87 bp | no | -1.67 (2.99); -1.79 (3.03) |
| `tight_trailing_stop` | +0.09 | -8.7 bp | -0.32 † | 75 bp | no | +4.87 (2.07); +2.57 (2.13) |
| `stop_5` | -0.07 | -15.3 bp | -0.93 † | 46 bp | no | +3.32 (1.87); +2.06 (1.86) |
| `mark_residual_label_lightgbm` | +0.07 | -0.7 bp | -0.02 † | 96 bp | no | +3.76 (4.20); +2.21 (4.02) |
| `zero_cost` | +0.06 | +8.1 bp | +14.28 | 2 bp | yes |  |
| `drawdown_brake` | -0.06 | -15.0 bp | -0.84 † | 50 bp | no | +0.99 (1.69); -1.29 (2.51) |
| `tabm` | -0.05 | +2.7 bp | +0.09 † | 86 bp | no |  |
| `quarterly_rotation` | +0.04 (on 24 shared quarters) | +142.2 bp | +1.27 † | 314 bp | no |  |
| `market_state` | +0.04 | +4.4 bp | +0.90 † | 14 bp | no |  |
| `lstm_1` | -0.04 | +2.0 bp | +0.07 † | 77 bp | no |  |
| `heavier_penalty` | +0.04 | +4.1 bp | +0.88 † | 13 bp | no |  |
| `cae` | -0.03 | -2.7 bp | -0.12 † | 63 bp | no |  |
| `volatility_target` | -0.03 | -10.6 bp | -0.87 † | 34 bp | no | +1.48 (1.23); -0.19 (1.25) |
| `trailing_5` | +0.02 | -11.4 bp | -0.44 † | 73 bp | no | +4.09 (2.03); +2.03 (2.07) |
| `alpha_25` | +0.01 | +1.1 bp | +1.48 † | 2 bp | no |  |
| `cae_linear` | +0.00 | +9.5 bp | +0.30 † | 89 bp | no |  |
| `position_cap_0.075` | +0.00 | -10.4 bp | -0.89 † | 33 bp | no | +2.20 (0.50); +0.00 (0.00) |
