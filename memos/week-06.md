# Weekly research memo — week 6: does financial structure improve an ETF forecast?

Worked comparison from course commit `c386a65` (22 Oct 2026): archived CAE and ridge runs on the book's richer ETF case (71 features, `fwd_ret_21d`, eight validation folds, validation 28 Dec 2015 to 29 Nov 2023, top five ETFs equally weighted at month end, net of costs). Mark's copy: `practice/week_06_cae_comparison.ipynb`. The holdout stays sealed.

## 1. What did I expect, and why? (written 23 Oct 2026, before running)

**Known before running, so not a prediction:** the course README gives the full-period figures: mean daily rank IC about 0.044 for ridge and 0.082 for CAE, net Sharpe 0.416 and 0.725. Both configurations were selected on validation Sharpe in an existing model search (CAE checkpoint 25, ridge alpha 1,000,000), so the full-period gap includes the selection.

**Why factor structure might help here:** ETFs are portfolios of overlapping assets, so their returns share a few common directions (equity beta, rates, credit, commodities). A CAE lets the 71 characteristics set each fund's exposure to those directions and scores the fund through them, where ridge must read the same relations from one linear map. With alpha 1,000,000 the ridge coefficients are heavily shrunk; ranking ignores scale, but a heavily shrunk linear map has little room to express interactions.

**Why the simpler model might be enough:** in our own four-feature pipeline (`cases/etfs/`, 19 Oct) the CAE run gave 0.3041 against the ridge baseline's 0.3343, and the linear autoencoder 0.3389; nothing separated from the baseline. Those runs answer a different comparison and are not combined with this one.

**The split and the expectation:** `SPLIT_YEAR = 2022`. In 2022 stocks and bonds fell together and the stock–bond correlation turned positive after two decades of being mostly negative. A factor structure learned on 2006–2021 training windows describes the old cross-asset relationships, so it is the year in which a learned exposure map should be most exposed to a change in structure. 2022 onward is also the period closest to the case's holdout, which starts in 2024.

Expected:
- **The CAE's advantage is smaller from 2022 than before it**, in both rank IC and net Sharpe, and may reverse in at least one year from 2022.
- Before 2022 the CAE leads, carrying most of the full-period gap.
- The advantage is concentrated in a few years rather than broad, given that the configurations were selected on the same period.

## 2. What stayed fixed, and the results (run 23 Oct 2026)

Fixed by the archive: the same 71 features, `fwd_ret_21d` label, eight validation folds, 99 ETFs and 188,473 matched ETF/date observations (28 Dec 2015 to 29 Nov 2023), the same top-five equal-weight long-only portfolio rebalanced at month end, next-bar open execution and the same costs. Only the forecasts differ. Both configurations were the best of their family on validation Sharpe.

| Model | Mean daily rank IC | Dates with positive IC | Net Sharpe | Compounded net return |
|---|---|---|---|---|
| Ridge (alpha 1,000,000) | 0.0437 | 54.2 % | 0.416 | +82 % |
| CAE (checkpoint 25) | 0.0825 | 60.8 % | 0.725 | +229 % |

These match the README's expected figures. 1,995 scored dates and trading sessions each.

## 3. Broad or concentrated?

**Concentrated.** By calendar year, the CAE's net return was ahead in 2016, 2017, 2019, 2020 and 2023 and behind in 2018, 2021 and 2022. One year carries the gap: in 2020 the CAE returned +39.3 % and ridge −22.9 %, a difference of 62 points, against 13 to 18 points in the other years the CAE led.

Two checks of our own on the bundled daily returns (not in the notebook):
- **Without 2020 the two are equal:** net Sharpe 0.661 for the CAE and 0.663 for ridge.
- **The daily return difference is not separated from zero** over the full period: Newey-West t 0.99 with 21 lags (0.96 with none, 0.92 with 63). The two portfolios' daily returns correlate 0.71.

**The declared split, 2022:** net Sharpe before 2022 was 0.84 for the CAE against 0.37 for ridge; from 2022 it was 0.40 against 0.55. **The expectation held: the advantage is not only smaller from 2022, it reverses.** In 2022 the CAE's mean IC was −0.002 against +0.032 for ridge. The split is descriptive: it is the same validation period cut in two, not a new holdout. The 2022-onward part covers 480 sessions, and the reversal is two years, so it cannot by itself show that the learned structure broke.

**Positive return with weak or negative IC:** in 2022 the CAE returned +8.5 % with a mean IC of −0.002, and in 2016 ridge returned +14.4 % with an IC of −0.003. Three things allow it:
- The IC scores the ordering of all 99 ETFs every day, while the portfolio acts once a month on the top five only. The ranking can be wrong in the middle and bottom and right at the top.
- The portfolio is long-only, so it earns the return of whatever it holds. In a year in which most funds rose, a weak ranking still holds funds that rose.
- Five funds and costs make the portfolio a small, lumpy sample of the forecast.

## 4. Which approach to retain, and the next comparison

**Retain ridge as the reference and keep the CAE as a candidate, not as the replacement.** The CAE's higher IC and Sharpe over the full period rest on one year. Without 2020 the Sharpes are the same, the daily difference has a t near 1, and from 2022 ridge is ahead. Both models were also selected on this very period, so the full-period gap includes the selection. That does not show the CAE is no better. It shows this evidence cannot tell.

**One further comparison:** the CAE against ridge across the other configurations of the same search (other checkpoints and alphas), not only each family's best. If the CAE's advantage holds across most of its configurations, it is less likely to be the selection; if only the best checkpoint leads, it is. The number of configurations searched would also let the gap be deflated for the trials behind it.

## 5. Causal reflection: skip-month momentum (`skip_recent_12_1`)

- **Proposed mechanism:** investors and fund flows respond slowly to news about an asset class, so a fund that rose over the past year, skipping the last month, keeps drifting as the information is absorbed.
- **Alternative explanation for the same association:** momentum is a label for asset-class exposure. In a period dominated by one class (for example growth equity in 2020), last year's winners are the funds most exposed to that class, and they keep winning because the class keeps winning, not because of slow absorption.
- **Distinguishing observation:** rank momentum within one asset class only, for example among the equity ETFs, or after removing each fund's exposure to its class. If the association survives within a class, slow absorption is supported. If it disappears, the class explains it.

This is reasoning, not an estimate. No causal estimator was run.

## What I am doing next

Treat "does structure help" as open for the ETF case. The next step is the selection-aware comparison in section 4, if the search results become available. Our own four-feature pipeline points the same way: CAE 0.304 against ridge 0.334, not separated.
