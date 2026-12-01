# Dated notes beside the holdout condition: etfs

`holdout_condition.md` is the condition as committed before week 10 (3 November 2026, commit
`27b3f67`) and is not edited. A committed holdout condition is never overwritten; what was learned
or decided afterwards is recorded here, each note with its date. Nothing in this file changes the
outcome of the round already decided: no variant cleared Holm, and the holdout stays sealed.

## 17 November 2026: what has been seen of the holdout (record only)

Running the course's week 10 notebook on this machine (3 and 9 November 2026) replayed the
course's own two-clause condition in the notebook's session folder and executed
`run.py --holdout` there for the baseline. `ledger/course_notebooks/week-10/results.csv` (a notebook
session folder, not this study's ledger and not committed) holds two rows labelled `promoted`,
scored on the holdout, Sharpe +0.9532: the same reading as the course README's +0.95. So the
baseline's holdout value has been computed locally by the course notebook as well as read in the
README. No challenger of this study has been run on the holdout, and `ledger/own_runs/results.csv` has
no holdout row.

## 24 and 26 November 2026: the count, the variance and the formula

**The count.** The ledger holds 83 rows, 81 completed runs and 45 configuration digests. Removing
5 baselines and 4 cost-assumption readings leaves 36 distinct configurations. My rule counts a
repeated run of the same settings once, and three settings were run twice under two code digests
(the snapshots differ only in the code digest line and in the newer release naming
`model = "ridge"`):

| Setting | Digest counted | Digest merged into it |
|---|---|---|
| 25% turnover limit | `85019b8d` (`mark_turnover_limit`) | `55cc0c08` (`turnover_limit`) |
| 10% stop | `36643bb2` (`stop_loss`) | `aa99c4b0` (`stop_loss`) |
| ridge alpha 25 | `d6730257` (`alpha_25`) | `3d5e79e5` (`stronger_regularization`) |

So the **trial count under my rule is 33**, and both numbers are reported: 36 distinct
configurations, 33 trials. The Bonferroni bar is 0.05 / 33 = 0.0015 (0.0014 at 36); the smallest
one-sided paired p is 0.031 either way, and the Holm-adjusted p is 1.000. Confirmed with the instructor.

**The variance.** The condition asks for a deflated Sharpe probability of at least 0.95 at the
trial count and does not name the variance. For the next candidate it is read against
**sampling-noise variance at the effective trial count** from the week 9 notebook. I chose this
after seeing both values for my best trial (0.22 with sampling noise at 33 trials, close to 1.00
with the trials' own scatter), on the instructor's advice: my trials are
near-copies (median pairwise correlation 0.84), so the scatter bar is too lenient and sampling
noise at the full count too strict. At the effective rank of 2.39 the probability for the best
trial is 0.911, below 0.95. Holm failed for every trial, so no decision depended on this choice.

**The formula.** The numbers above come from the `deflate` helper of the week 9 notebook, which is
the Lopez de Prado, Lipton and Zoonekynd (2025) form (unit 8.3): the expected best of K zero-skill
Sharpe ratios and its standard deviation are taken from the distribution of the maximum of K
normals, and the p-value is the upper tail of the observed Sharpe ratio against them. It is not
the earlier Bailey and Lopez de Prado form, which gives different numbers. The sampling-noise
variance is the Sharpe ratio's variance on the best trial's own sample (79 months), with its
first-order autocorrelation (-0.08).

## 26 November 2026: trial 34

`mark_residual_label` (`e22fd488`), the market-adjusted label with ridge, was declared in
`experiments/mark_residual_label.toml` and committed before it ran. It is a new trial,
so the record now holds 37 distinct configurations and **34 trials under my rule**; the Bonferroni
bar is 0.05 / 34 = 0.0015. Its paired Newey-West t against the baseline is -0.83. Nothing clears
Holm, and the holdout stays sealed.

## 27 November 2026: the weekly baseline

`mark_weekly_baseline` (`ee788c99`), the baseline decided weekly on a five-session label, was
declared in `experiments/mark_weekly_baseline.toml` and committed before it ran on 26
November. It was run twice with the same digest and the same result: two rows, one trial. It is a
reference for later weekly comparisons, but it is a new configuration, so I count it. The record
holds 86 rows, 38 distinct configurations and **35 trials under my rule**; the Bonferroni bar is
0.05 / 35 = 0.0014. Nothing clears Holm, and the holdout stays sealed.

## 28 November 2026: the market-adjusted label with LightGBM

`mark_residual_label_lightgbm` (`6d6cad86`), declared on 26 November in
`experiments/mark_residual_label_lightgbm.toml` and committed before it ran. The record
holds 87 rows, 39 distinct configurations and **36 trials under my rule**; the Bonferroni bar is
0.05 / 36 = 0.0014. Its paired Newey-West t is -0.02 against the `lightgbm` run and its book minus
equal weight has a t of 0.78. Nothing clears Holm, and the holdout stays sealed.

## 1 December 2026: this copy (record only)

In this repository the record section of `holdout_condition.md` gives the 4 October wording in
English translation in place of the Danish original, and file paths follow this repository's
folders. The clause itself is unchanged, and the original stays as committed in my private record.
