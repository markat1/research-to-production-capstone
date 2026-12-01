# Weekly research memo, week 8: risk rules and the kill switch

*Written on 1 December 2026 from my running notes (kept privately, in Danish) and the ledger, not in the week itself. The runs and their dates are in `ledger/own_runs/results.csv`.*

## What was I trying to find out, and why that?

Whether a risk rule improves the worst months beyond what holding less would do, and what my kill switch should be.

## What did I do, and what happened?

Stops, trailing stops, a turnover limit, a position cap, a volatility target and a drawdown brake (my own turnover limit on 17 October, the others from the week's notebook). None changes the mean return reliably; the 8% trailing stop hurts in 0 of 7 years (t -1.98). The 25% turnover limit raises the objective most (+0.24, t 1.17), but 2019 carries it, a 10% limit gains less, and four fifths of the gain is still there at zero cost. Tight trailing stops are the exception: the tail worsens step by step from 4% to 5% to 8%, at the larger step also at equal volatility. Kill switch (rule A): flatten after a daily shadow loss below -3.75%, out at least five sessions.

## What do I now believe, how confident am I, and what would change my mind?

I believe the turnover limit's gain is market exposure (beta 0.78 to 0.88), not saved cost, and that the position cap and the volatility target only make the book smaller. I trust the stop pattern as far as the fill assumption goes: a stop is assumed to fill at its level, which daily data cannot check.

## What am I doing next, and why that rather than the alternatives?

Count the trials and apply the correction before believing any of it. The alternative, trying more stop levels, would add trials to a family that already has many.

Hours spent this week:
