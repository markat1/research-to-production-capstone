# Weekly research memo, week 10: from research to a live process

*Written on 1 December 2026 from my running notes (kept privately, in Danish) and the ledger, not in the week itself. The runs and their dates are in `ledger/own_runs/results.csv`.*

## What was I trying to find out, and why that?

What it would take to run the baseline live so that it does what the backtest did, without any claim about performance.

## What did I do, and what happened?

I worked through the week's material and wrote the first half of the deployment plan: a route that can send a market-on-open order (the backtest fills at the open after the decision), order ids derived from the intent with a journal and a reconciliation before every decision, parity checked boundary by boundary, and three phases (shadow, canary at 10%, full) with rollback tested before the first promotion.

## What do I now believe, how confident am I, and what would change my mind?

I believe no phase can test performance: a Sharpe shortfall of 0.22 would need about 160 years of monthly returns to show. The phases test that the system behaves, and I am confident that is the right thing to ask of them.

## What am I doing next, and why that rather than the alternatives?

The monitoring half of the plan. The route is still to be decided: the course's default is Interactive Brokers, Alpaca is quicker to start with but the course warns about its data, and either must send a market-on-open order. Paper trading is the next practical step after submission.

Hours spent this week:
