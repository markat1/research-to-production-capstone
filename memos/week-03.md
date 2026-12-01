# Weekly research memo, week 3: features

*Written on 1 December 2026 from my running notes (kept privately, in Danish) and the ledger, not in the week itself. The runs and their dates are in `ledger/own_runs/results.csv`.*

## What was I trying to find out, and why that?

Whether the window a feature is measured over matters: a one-year trend instead of half a year, and a one-month volatility instead of a quarter.

## What did I do, and what happened?

Two runs on 12 October, each changing one window. `trend_252`: objective 0.33 to 0.44, mean difference 7 bp a month, Newey-West t 0.18, sign flipping from year to year (-11.6% in 2017, +11.9% in 2019, -13.2% in 2020). `vol_21`: 0.33 to 0.18, t -0.69. Changing the window also changes the column name the model asks for, so both decisions have to move together or stage 5 stops.

## What do I now believe, how confident am I, and what would change my mind?

I believe neither window is better or worse in a way 81 months can show. The trend result is another strategy that happened to end higher, not an improvement. A result with the same sign in most years and a t near 2 would change my mind.

## What am I doing next, and why that rather than the alternatives?

Look at the label, which the course says moves results most.

Hours spent this week:
