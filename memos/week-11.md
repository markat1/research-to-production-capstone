# Weekly research memo, week 11: monitoring, and the trials after week 9

*Written on 1 December 2026 from my running notes (kept privately, in Danish) and the ledger, not in the week itself. The runs and their dates are in `ledger/own_runs/results.csv`.*

## What was I trying to find out, and why that?

Two things. What monitoring can and cannot tell me about this strategy once it runs. And, after reading every run against equal weight, whether there is anything beyond beta in the panel.

## What did I do, and what happened?

Monitoring: on my own 81 monthly returns a 20-month rolling Sharpe has a standard error of 0.78 against a Sharpe of 0.33, and a critical alert fires in 40% of periods with no change. Trials, each declared and committed before running: a label with the market taken out, with ridge (failed its conditions; the book moved into bills, beta 0.31) and with LightGBM (passed; beta 1.22 to 1.03, mean return unchanged, IC +0.024 with t 1.42); and a weekly baseline (362 periods, 0.50 against 0.59 for equal weight).

## What do I now believe, how confident am I, and what would change my mind?

I believe most of what my trials moved was market risk, and that the label does what it should where the model can use it. I am confident in the first and not in the second: nothing separates from zero and 2017 carries much of the LightGBM result. A weekly run with the same sign would raise my confidence.

## What am I doing next, and why that rather than the alternatives?

LightGBM on the market-adjusted label, decided weekly, against a weekly LightGBM reference. The alternatives were scaling the residual by the fund's own volatility or going long-short; I asked the instructor which he would check first.

Hours spent this week:
