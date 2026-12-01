# Weekly research memo, week 7: strategy design

*Written on 1 December 2026 from my running notes (kept privately, in Danish) and the ledger, not in the week itself. The runs and their dates are in `ledger/own_runs/results.csv`.*

## What was I trying to find out, and why that?

Whether the rules after the forecast (how many funds, how they are weighted, what trading costs) change the result more than the forecast does.

## What did I do, and what happened?

`fewer_holdings` (top 5, 12 October): objective +0.11, t 1.16, and the worst months clearly worse (CVaR -2.8 points), which disappears at equal volatility. `mark_inverse_volatility` (17 October): +0.11, t 0.41. `expensive_execution` (25 bp instead of 10): 0.33 to 0.24, t -14, in 0 of 7 years.

## What do I now believe, how confident am I, and what would change my mind?

I believe five funds is a choice about concentration, not a better strategy, and that the cost run is arithmetic: the same trades with a larger bill. I am confident cost is not the problem here: the break-even is 62 bp against 10, and with zero cost the book still trails equal weight (0.40 against 0.48). The open question is the edge.

## What am I doing next, and why that rather than the alternatives?

Risk rules, to see whether they change the shape of the losses or only the size of the book. The alternative, a finer cost model, would refine a number that is not what holds the strategy back.

Hours spent this week:
