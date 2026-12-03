# Capstone: Research to Production (ML4T), cohort 2

**Start with the report: [`capstone_report.pdf`](capstone_report.pdf)** (the same text as
[`capstone_report.md`](capstone_report.md) and `capstone_report.docx`). Everything it cites is in
this repository, which holds only my own files.

The full sensitivity ranking, every comparison behind the report with its smallest detectable difference, is in [`sensitivity_ranking.md`](sensitivity_ranking.md).

## What is where

| Folder | What it holds | Path in the course repository |
|---|---|---|
| `ledger/own_runs/` | My ledger for the ETF case: `results.csv`, with the configuration snapshot (`configs/`) and return series (`returns/`) of every run | `study/etfs/` |
| `ledger/course_notebooks/week-NN/` | The ledgers the course notebooks wrote on my machine in weeks 4 to 8 and 10, which my trial count includes (results, configs and returns only) | `study/sessions/week-NN/etfs/` |
| `memos/` | Weekly memos. Weeks 2 and 6 were written in the week; the others were written on 1 December 2026 from my notes and say so | `study/memos/` |
| `experiments/` | My experiment files, each committed before its run | `cases/etfs/experiments/` |
| `holdout/` | The holdout condition as committed before week 10, and the dated notes beside it | `study/etfs/` |
| `code_changes/` | The lines I added to two of the course's stages: inverse-volatility weights in `06_positions.py` (17 October) and the market-adjusted label in `02_labels.py` (26 November). Only my additions are shown; the defaults are unchanged | `cases/etfs/` |
| `analysis/` | The week 9 method run on my own ledger (`week_09_own_ledger/`: the printed results, `summary.json` and the 40 `compare.py` outputs behind the ranking table), the scripts behind the readings against equal weight (beta, alpha), and my kill-switch rule from week 8 | `practice/` in my working copy |

Paths written inside the experiment files and the scripts are the course's paths, since that is
where the files ran (course commit `121e1be`, 1 December 2026). The course's own code and notebooks
are not part of this repository.

## The baseline, stage by stage

The strategy is built in the case's eight stages. A trial in the report changes one of these choices.

| Stage | What it decides | The baseline's choice |
|---|---|---|
| 1 Observations | which rows may be used | every fund and session in the panel |
| 2 Labels | what the model is asked to predict | the return over the next 21 sessions, open to open, decided at month end |
| 3 Features | what the model sees | six-month trend, six-month Sharpe ratio, three-month volatility |
| 4 Splits | how training and testing are separated | annual walk-forward folds after eleven training years |
| 5 Predictions | the model | ridge regression |
| 6 Positions | what is held | the ten highest-ranked funds in equal weight, long only |
| 7 Backtest | what trading costs | 10 bp per leg |
| 8 Diagnostics | what is measured | net Sharpe ratio on the development folds |

## The data

| Data | |
|---|---|
| Source | The course's frozen data release; the same panel can be rebuilt from Yahoo Finance |
| Content | Daily prices and volume for 100 ETFs |
| Coverage | 3 January 2006 to 31 December 2025 (470,662 rows) |
| Development period | Scored months January 2017 to September 2023 (81 months) |
| Holdout | From 1 January 2024, sealed |

## Counts

87 rows: 31 in `ledger/own_runs/` and 56 in `ledger/course_notebooks/`. 85 completed runs (two rows
in the week 10 folder are the course notebook's holdout runs of the course's baseline). 39 distinct
configurations and 36 trials under my rule: baselines, cost readings and three settings run twice
under two code digests are not counted again. The week 9 notebook's replay folder is the course's
own example ledger and is not part of my record.

The week 9 method in `analysis/` was run on 24 November 2026, at 83 rows and 33 trials; three
trials added on 26 and 28 November bring the record to the counts above.

## Code digests

My runs from 26 November carry a code digest that differs from the course's, because
`02_labels.py` holds my added decision; `compare.py` shows this as a `code:` line. The course's
pinned-digest test for the hand-written path fails for the same reason; its objective (0.3359) is
unchanged.
