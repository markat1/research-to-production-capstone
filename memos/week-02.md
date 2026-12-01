# Weekly research memo — week 2 (caught up 12 October 2026)

Runs by Mark on course release 6da7d19 with the current course data (CME continuous series refreshed after the 29 Sep roll fix). Phase 1: nothing declared in advance.

## What was I trying to find out, and why that?

Whether a data-construction choice changes the result: on the ETF case, striking the label at the close instead of the next open (`close_to_close`, decision `data.price-convention`); on the futures case, labelling the front contract's own returns instead of the back-adjusted series (`raw_front`, decision `label.price-basis`).

## What did I do, and what happened?

- ETF: `baseline_uge` +0.3343 → `close_to_close` +0.4767; 81 paired months, mean difference +0.0023, Newey-West t +0.61, helped in 5 of 7 years. The periods do not separate the runs.
- CME: `baseline` +0.5789 → `raw_front` +0.6160; 259 paired weeks, mean difference +0.00016, Newey-West t +0.47, helped in 3 of 5 years. The periods do not separate the runs.

## What do I now believe, how confident am I, and what would change my mind?

The comparison says neither construction change is distinguishable from period noise in either market. What had to be looked at outside it is whether the label measures a return the strategy can actually earn: on the ETF case, which executable price the design intends (the next open, where the strategy trades, against a later close), and on the futures case, whether a return that crosses a roll is a market move or the roll jump itself, which a Sharpe ratio cannot see. I would act on the construction argument, not on the comparison: keep the label on the price the strategy trades and on the back-adjusted futures series, since a higher Sharpe from a label the book cannot earn is not an improvement.

The two markets answer differently because the question is different: on a daily equity panel the choice is only which timestamp is executable, while on futures the raw front series contains roll jumps that are not returns anyone earned.

## What am I doing next, and why that rather than the alternatives?

Week 3's window changes. The optional roll-seam diagnostic (returns that cross a roll, raw against adjusted) is the measurement that could judge the futures change, and is the natural stretch if there is time.

Note: the week 2 README's instructor table for the futures change (+0.4174 → +0.3571, t −0.24) was produced on data release 1 (2026-09-16), before the CME roll fix; our numbers use the refreshed series, which is why both the level and the sign of the difference differ.

Hours spent this week: about 0.5 (catch-up run on 12 Oct).
