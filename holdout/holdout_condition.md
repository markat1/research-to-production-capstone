# Holdout access condition: etfs

**One clause.** The holdout (from 2024-01-01, `HOLDOUT_START` in `cases/etfs/settings.py`) opens in
week 10 only for a rule variant that, on the development folds, both

- beats the baseline at 5% under Holm, using the one-sided paired Newey-West p-value from
  `compare.py`, corrected over every trial in the explored family (completed, distinct
  configurations, not the baseline, not a repeat, not a sensitivity reading such as a cost
  assumption), and
- has a deflated Sharpe probability of at least 0.95 at that same trial count.

**If no variant clears both, the holdout stays sealed.** Week 10 then starts from the baseline as a
frozen reference, with no holdout claim, and the capstone reports that outcome.

## Record of how this condition was set

- **First written 4 October 2026**, before the correction was run, in my private notes
  (commit `21b045f`, 10:42 UTC). Translated from the Danish original: *"The holdout opens in
  week 10 only for a rule variant that, on development data, both beats the baseline at 5% with
  Holm over all 15 alternatives in the explored family on the current release and has a deflated
  Sharpe probability of at least 0.95 with K = 20; if no variant clears both, the holdout stays
  sealed, and week 10 starts from the baseline as a frozen reference without a holdout claim."*
  The counts in it (15 alternatives,
  K = 20) were the explored family at the time; the family has grown with every run since, and the
  count is the one the week 9 rule gives.
- **Result on 4 October:** no variant cleared it (`turnover_limit`, Holm p 0.121; DSR 0.935 at
  K = 20). Holdout sealed.
- **A two-clause version was written on 17 October 2026** (commit `bcacee9`), sending the
  baseline to the holdout when no challenger clears. It was written after the 4 October condition
  had already failed. The week 9 notebook (section 4) says a one-clause condition "is equally
  defensible; choosing between the two after the first has failed is not." The 17 October version
  is therefore withdrawn, and the condition first committed applies.
- **What has been seen of the holdout:** no holdout run exists in `ledger/own_runs/results.csv`. The
  course's own material (week 10 README and notebook, section 2) shows the course's ETF baseline
  opened on the holdout (Sharpe +0.95 over 22 months); that reading was first seen in the week 10
  README on 18 October 2026, after both conditions above were committed. It is not a run of this study and does not change the condition.

Committed before week 10, and not changed after.
