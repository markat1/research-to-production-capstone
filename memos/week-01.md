# Weekly research memo, week 1: the study folder, the configuration and the ledger

*Written on 1 December 2026 from my running notes (kept privately, in Danish) and the ledger, not in the week itself. The runs and their dates are in `ledger/own_runs/results.csv`.*

## What was I trying to find out, and why that?

Whether I could run the ETF case end to end and get a row in the ledger that says exactly what produced it. Everything later compares runs, so the first thing to settle was that a run can be found again.

## What did I do, and what happened?

I ran the baseline (`baseline_uge`, `7a17c97a`, 4 October): net development Sharpe ratio 0.3343 over 81 months. An earlier run from 19 September (`weekend_baseline`, 0.42 over 83 months) is from before a correction to the case and is kept in the ledger as a row, not as a result.

## What do I now believe, how confident am I, and what would change my mind?

I believe a number is only usable with its digest: the same settings gave 0.3343 three times under three code versions, and a different number under the old code. I am confident in that. I had no view yet on whether 0.33 is good.

## What am I doing next, and why that rather than the alternatives?

Change one decision at a time from this baseline and compare each with `compare.py`.

Hours spent this week:
