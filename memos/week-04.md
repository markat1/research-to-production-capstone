# Weekly research memo, week 4: labels

*Written on 1 December 2026 from my running notes (kept privately, in Danish) and the ledger, not in the week itself. The runs and their dates are in `ledger/own_runs/results.csv`.*

## What was I trying to find out, and why that?

Whether asking the model to look three months ahead instead of one gives a better signal, and whether the holding period has to follow.

## What did I do, and what happened?

Two runs on 12 October. `longer_horizon` (63-session label, still held a month): objective 0.63, the highest in my record, but it covers two months fewer than the baseline; on the 79 shared months the difference is +0.19, t 1.29. `quarterly_rotation` (63-session label, held a quarter): +0.04 on 24 shared quarters, t 1.27. Compared directly, the two differ by -0.06 (t -0.31).

## What do I now believe, how confident am I, and what would change my mind?

I believe the headline 0.63 overstates the gain: part is the missing months, the label does not match the holding period and the labels overlap, and the book's beta is 1.12. I am fairly confident it is not separable from the baseline. More periods would change that, which 24 quarters cannot give.

## What am I doing next, and why that rather than the alternatives?

Hold the label and change the model. The alternatives were path-dependent labels (triple barrier, trend scanning), which ask one model to predict several horizons at once.

Hours spent this week:
