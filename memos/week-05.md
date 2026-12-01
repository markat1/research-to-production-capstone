# Weekly research memo, week 5: model capacity

*Written on 1 December 2026 from my running notes (kept privately, in Danish) and the ledger, not in the week itself. The runs and their dates are in `ledger/own_runs/results.csv`.*

## What was I trying to find out, and why that?

Whether a model with more capacity than ridge ranks the funds better: gradient boosting first, then networks.

## What did I do, and what happened?

Gradient boosting on 12 October, with my expectation written in the experiment file before the run (the Sharpe moves, the paired t stays below 2): 0.33 to 0.62, t 1.86. On 19 October LightGBM (0.47 and 0.50), TabM (0.28), LSTM with 1, 12 and 24 months of history (0.30, 0.53, 0.55) and N-BEATS (0.01). Read later against each other: the LSTM's ordered history adds nothing measurable (t 0.94 and 0.17), no network ranks ahead of gradient boosting (t -0.83 and -1.89), and two settings of gradient boosting differ by more (0.14) than gradient boosting and the LSTM (0.06).

## What do I now believe, how confident am I, and what would change my mind?

I believe the model is not the bottleneck on three features and 81 months, and that my best t of 1.86 belongs to one setting and one seed. The same LSTM gave 0.55 on my machine and 0.48 in the course's output. Averaged seeds that still lead would change my mind.

## What am I doing next, and why that rather than the alternatives?

Keep ridge and gradient boosting and stop adding models. The alternative, tuning the networks, adds trials without adding data.

Hours spent this week:
