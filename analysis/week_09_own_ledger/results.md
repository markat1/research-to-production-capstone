# Week 9 on my own ledger: count, correction and the six readings

My record of the ETF case, read with the week 9 notebook's own functions. The declaration (rule
and expectations) is in my private notes, dated 17 November 2026, and was committed before this
notebook was run.

This file is the printed output of that run. The notebook itself is built on the course's week 9
notebook and is not reproduced here; `summary.json` holds every number, and `compare/` the 40
comparisons.

## The record

`RECORD` is all of `study/`, as the week 9 README prescribes. `read_record` is the course's (cell
21): it reads every `results.csv` for the case under `study/` and skips the week 9 notebook's own
replay.

```
83 rows from 7 folders
shape: (7, 4)
┌───────────────────────┬──────┬───────────┬──────────────────┐
│ path                  ┆ rows ┆ completed ┆ distinct_configs │
│ ---                   ┆ ---  ┆ ---       ┆ ---              │
│ str                   ┆ u32  ┆ u32       ┆ u32              │
╞═══════════════════════╪══════╪═══════════╪══════════════════╡
│ etfs                  ┆ 28   ┆ 28        ┆ 28               │
│ sessions/week-04/etfs ┆ 6    ┆ 6         ┆ 3                │
│ sessions/week-05/etfs ┆ 4    ┆ 4         ┆ 4                │
│ sessions/week-06/etfs ┆ 22   ┆ 22        ┆ 2                │
│ sessions/week-07/etfs ┆ 4    ┆ 4         ┆ 2                │
│ sessions/week-08/etfs ┆ 15   ┆ 15        ┆ 13               │
│ sessions/week-10/etfs ┆ 4    ┆ 4         ┆ 3                │
└───────────────────────┴──────┴───────────┴──────────────────┘
```

## 1. Five counts

The course's `count_record` (cell 25) with two adaptations: baselines are recognised from a list of
labels, and holdout rows are counted separately.

```
shape: (1, 10)
┌───────────┬──────────────┬───────────┬────────┬─────────────────────────┬──────────────────┬───────────┬──────────────────────┬───────────────────┬───────────────────────┐
│ every_row ┆ holdout_rows ┆ completed ┆ failed ┆ distinct_configurations ┆ distinct_results ┆ baselines ┆ sensitivity_readings ┆ repeated_settings ┆ trials_under_the_rule │
│ ---       ┆ ---          ┆ ---       ┆ ---    ┆ ---                     ┆ ---              ┆ ---       ┆ ---                  ┆ ---               ┆ ---                   │
│ i64       ┆ i64          ┆ i64       ┆ i64    ┆ i64                     ┆ i64              ┆ i64       ┆ i64                  ┆ i64               ┆ i64                   │
╞═══════════╪══════════════╪═══════════╪════════╪═════════════════════════╪══════════════════╪═══════════╪══════════════════════╪═══════════════════╪═══════════════════════╡
│ 83        ┆ 2            ┆ 81        ┆ 0      ┆ 45                      ┆ 39               ┆ 5         ┆ 4                    ┆ 3                 ┆ 33                    │
└───────────┴──────────────┴───────────┴────────┴─────────────────────────┴──────────────────┴───────────┴──────────────────────┴───────────────────┴───────────────────────┘
shape: (33, 6)
┌───────────────────────┬─────────────────────────┬──────────────────────────────┬──────────┬──────────┬─────────────────┐
│ path                  ┆ label                   ┆ decision                     ┆ config   ┆ code     ┆ objective_value │
│ ---                   ┆ ---                     ┆ ---                          ┆ ---      ┆ ---      ┆ ---             │
│ str                   ┆ str                     ┆ str                          ┆ str      ┆ str      ┆ f64             │
╞═══════════════════════╪═════════════════════════╪══════════════════════════════╪══════════╪══════════╪═════════════════╡
│ etfs                  ┆ gradient_boosting       ┆ model.family                 ┆ 3b359c14 ┆ 12b1555e ┆ 0.6154          │
│ etfs                  ┆ longer_horizon          ┆ label.horizon                ┆ 589be590 ┆ ce709498 ┆ 0.6266          │
│ etfs                  ┆ quarterly_rotation      ┆ schedule                     ┆ 27b551df ┆ ce709498 ┆ 0.4851          │
│ etfs                  ┆ latent_loadings         ┆ feature.latent-loadings      ┆ aac50086 ┆ 1851c53a ┆ 0.4734          │
│ etfs                  ┆ fewer_holdings          ┆ strategy.position-sizing     ┆ 81ec80ac ┆ ce709498 ┆ 0.4470          │
│ etfs                  ┆ stop_loss               ┆ risk.position-rules          ┆ 36643bb2 ┆ ce709498 ┆ 0.1843          │
│ etfs                  ┆ close_to_close          ┆ data.price-convention        ┆ 0a2ca490 ┆ ce709498 ┆ 0.4767          │
│ etfs                  ┆ trend_252               ┆ feature.lookback-windows     ┆ 00f1b978 ┆ ce709498 ┆ 0.4424          │
│ etfs                  ┆ vol_21                  ┆ feature.lookback-windows     ┆ 0a82e52a ┆ ce709498 ┆ 0.1774          │
│ etfs                  ┆ mark_inverse_volatility ┆ portfolio.allocator          ┆ 16db1e41 ┆ 7e669047 ┆ 0.4449          │
│ etfs                  ┆ mark_turnover_limit     ┆ risk.exposure-control        ┆ 85019b8d ┆ 7e669047 ┆ 0.5749          │
│ etfs                  ┆ lightgbm                ┆ model.capacity-progression   ┆ 4fd3fca7 ┆ 9309fe65 ┆ 0.4740          │
│ etfs                  ┆ lightgbm_15             ┆ model.capacity-progression   ┆ b40a8a5c ┆ 9309fe65 ┆ 0.4985          │
│ etfs                  ┆ tabm                    ┆ model.tabular-dl-adoption    ┆ df1bea7a ┆ 9309fe65 ┆ 0.2848          │
│ etfs                  ┆ ipca                    ┆ model.latent-factor-adoption ┆ 580e1874 ┆ 9309fe65 ┆ 0.1645          │
│ etfs                  ┆ ipca_1                  ┆ model.factor-count           ┆ d8003b88 ┆ 9309fe65 ┆ 0.4786          │
│ etfs                  ┆ cae                     ┆ model.latent-factor-adoption ┆ c51bee12 ┆ 9309fe65 ┆ 0.3041          │
│ etfs                  ┆ cae_linear              ┆ model.latent-factor-adoption ┆ 21136e9f ┆ 9309fe65 ┆ 0.3389          │
│ etfs                  ┆ lstm                    ┆ model.sequence-adoption      ┆ b0095d5f ┆ 9309fe65 ┆ 0.5344          │
│ etfs                  ┆ lstm_1                  ┆ model.sequence-adoption      ┆ c2946587 ┆ 9309fe65 ┆ 0.2970          │
│ etfs                  ┆ lstm_24                 ┆ model.sequence-adoption      ┆ 6d192fa8 ┆ 9309fe65 ┆ 0.5534          │
│ etfs                  ┆ nbeats                  ┆ model.sequence-architecture  ┆ 830f9920 ┆ 9309fe65 ┆ 0.0149          │
│ sessions/week-05/etfs ┆ alpha_25                ┆ model.linear-regularizer     ┆ d6730257 ┆ ce709498 ┆ 0.3437          │
│ sessions/week-05/etfs ┆ market_state            ┆ feature.count-and-selection  ┆ 21d843b6 ┆ ce709498 ┆ 0.3725          │
│ sessions/week-05/etfs ┆ heavier_penalty         ┆ model.alpha+features         ┆ 72a27c05 ┆ ce709498 ┆ 0.3693          │
│ sessions/week-08/etfs ┆ trailing_stop           ┆ trailing_stop                ┆ 23b3a6fa ┆ 9309fe65 ┆ 0.0236          │
│ sessions/week-08/etfs ┆ trailing_5              ┆ trailing_5                   ┆ 781d80d5 ┆ 9309fe65 ┆ 0.3497          │
│ sessions/week-08/etfs ┆ tight_trailing_stop     ┆ tight_trailing_stop          ┆ 2028a2ac ┆ 9309fe65 ┆ 0.4202          │
│ sessions/week-08/etfs ┆ stop_5                  ┆ stop_5                       ┆ 70acd717 ┆ 9309fe65 ┆ 0.2608          │
│ sessions/week-08/etfs ┆ position_cap_0.075      ┆ position_cap_0.075           ┆ fa7123be ┆ 9309fe65 ┆ 0.3343          │
│ sessions/week-08/etfs ┆ volatility_target       ┆ volatility_target            ┆ b92b9c19 ┆ 9309fe65 ┆ 0.3062          │
│ sessions/week-08/etfs ┆ drawdown_brake          ┆ drawdown_brake               ┆ 9bdcc6ac ┆ 9309fe65 ┆ 0.2773          │
│ sessions/week-08/etfs ┆ turnover_0.1            ┆ turnover_0.1                 ┆ 06e292f9 ┆ 9309fe65 ┆ 0.4204          │
└───────────────────────┴─────────────────────────┴──────────────────────────────┴──────────┴──────────┴─────────────────┘
```

**Reproducibility** (the course's cell 23): every objective recomputed from its return series.

```
54 completed runs (per folder and digest); largest difference between the ledger's objective and the recomputed one: 0.00e+00 (stronger_regularization, sessions/week-10/etfs)
```

## 2. Spread and effective number

The course's cells 27 and 29, but over every distinct configuration in the whole record (the
course uses only the path `main`). The quarterly rotation is left out because it has a different
calendar.

```
shape: (1, 7)
┌──────┬────────┬─────────────┬────────────────┬────────────┬────────────┬────────┐
│ runs ┆ months ┆ observed_sd ┆ independent_sd ┆ difference ┆ detectable ┆ t      │
│ ---  ┆ ---    ┆ ---         ┆ ---            ┆ ---        ┆ ---        ┆ ---    │
│ i64  ┆ i64    ┆ f64         ┆ f64            ┆ f64        ┆ f64        ┆ f64    │
╞══════╪════════╪═════════════╪════════════════╪════════════╪════════════╪════════╡
│ 44   ┆ 81     ┆ 0.1437      ┆ 0.3849         ┆ 0.2412     ┆ 0.1162     ┆ 5.8113 │
└──────┴────────┴─────────────┴────────────────┴────────────┴────────────┴────────┘
shape: (1, 7)
┌──────┬───────────────┬─────────────────────────────┬──────────────────────────────┬────────────────┬──────────────────┬──────────┐
│ runs ┆ common_months ┆ median_pairwise_correlation ┆ tenth_percentile_correlation ┆ effective_rank ┆ marchenko_pastur ┆ clusters │
│ ---  ┆ ---           ┆ ---                         ┆ ---                          ┆ ---            ┆ ---              ┆ ---      │
│ i64  ┆ i64           ┆ f64                         ┆ f64                          ┆ f64            ┆ f64              ┆ f64      │
╞══════╪═══════════════╪═════════════════════════════╪══════════════════════════════╪════════════════╪══════════════════╪══════════╡
│ 44   ┆ 79            ┆ 0.8380                      ┆ 0.6353                       ┆ 2.3918         ┆ 1.0000           ┆ 2.0000   │
└──────┴───────────────┴─────────────────────────────┴──────────────────────────────┴────────────────┴──────────────────┴──────────┘
```

## 3. Each trial against its baseline

The course's cell 95 with `compare.py`'s own functions. The baseline is the one with the same code
digest in my ledger (see the rule in the setup above).

```
shape: (33, 12)
┌───────────────────────┬─────────────────────────┬──────────────────────┬───────────┬──────────────────┬─────────┬────────────┬─────────────────┬─────────┬─────────────┬────────┬────────┐
│ path                  ┆ label                   ┆ baseline             ┆ objective ┆ objective_change ┆ periods ┆ compounded ┆ mean_difference ┆ t       ┆ p_one_sided ┆ holm   ┆ bh     │
│ ---                   ┆ ---                     ┆ ---                  ┆ ---       ┆ ---              ┆ ---     ┆ ---        ┆ ---             ┆ ---     ┆ ---         ┆ ---    ┆ ---    │
│ str                   ┆ str                     ┆ str                  ┆ f64       ┆ f64              ┆ i64     ┆ bool       ┆ f64             ┆ f64     ┆ f64         ┆ f64    ┆ f64    │
╞═══════════════════════╪═════════════════════════╪══════════════════════╪═══════════╪══════════════════╪═════════╪════════════╪═════════════════╪═════════╪═════════════╪════════╪════════╡
│ etfs                  ┆ lstm_24                 ┆ baseline_okt19       ┆ 0.5534    ┆ 0.2192           ┆ 81      ┆ false      ┆ 0.0032          ┆ 1.8639  ┆ 0.0312      ┆ 1.0000 ┆ 0.4427 │
│ etfs                  ┆ gradient_boosting       ┆ baseline_okt19       ┆ 0.6154    ┆ 0.2811           ┆ 81      ┆ false      ┆ 0.0056          ┆ 1.8568  ┆ 0.0317      ┆ 1.0000 ┆ 0.4427 │
│ sessions/week-05/etfs ┆ alpha_25                ┆ baseline_uge         ┆ 0.3437    ┆ 0.0094           ┆ 81      ┆ false      ┆ 0.0001          ┆ 1.4794  ┆ 0.0695      ┆ 1.0000 ┆ 0.4427 │
│ etfs                  ┆ lstm                    ┆ baseline_okt19       ┆ 0.5344    ┆ 0.2001           ┆ 81      ┆ false      ┆ 0.0030          ┆ 1.4602  ┆ 0.0721      ┆ 1.0000 ┆ 0.4427 │
│ etfs                  ┆ ipca_1                  ┆ baseline_okt19       ┆ 0.4786    ┆ 0.1444           ┆ 81      ┆ false      ┆ 0.0055          ┆ 1.3554  ┆ 0.0876      ┆ 1.0000 ┆ 0.4427 │
│ etfs                  ┆ longer_horizon          ┆ baseline_uge         ┆ 0.6266    ┆ 0.2924           ┆ 79      ┆ false      ┆ 0.0043          ┆ 1.2882  ┆ 0.0988      ┆ 1.0000 ┆ 0.4427 │
│ etfs                  ┆ quarterly_rotation      ┆ baseline_uge         ┆ 0.4851    ┆ 0.1509           ┆ 24      ┆ true       ┆ 0.0142          ┆ 1.2667  ┆ 0.1026      ┆ 1.0000 ┆ 0.4427 │
│ etfs                  ┆ mark_turnover_limit     ┆ allocator_code_check ┆ 0.5749    ┆ 0.2407           ┆ 81      ┆ false      ┆ 0.0029          ┆ 1.1700  ┆ 0.1210      ┆ 1.0000 ┆ 0.4427 │
│ etfs                  ┆ fewer_holdings          ┆ baseline_uge         ┆ 0.4470    ┆ 0.1128           ┆ 81      ┆ false      ┆ 0.0029          ┆ 1.1572  ┆ 0.1236      ┆ 1.0000 ┆ 0.4427 │
│ etfs                  ┆ latent_loadings         ┆ latent_rows_baseline ┆ 0.4734    ┆ 0.1294           ┆ 81      ┆ false      ┆ 0.0024          ┆ 1.0743  ┆ 0.1413      ┆ 1.0000 ┆ 0.4427 │
│ etfs                  ┆ lightgbm_15             ┆ baseline_okt19       ┆ 0.4985    ┆ 0.1643           ┆ 81      ┆ false      ┆ 0.0035          ┆ 1.0470  ┆ 0.1476      ┆ 1.0000 ┆ 0.4427 │
│ etfs                  ┆ lightgbm                ┆ baseline_okt19       ┆ 0.4740    ┆ 0.1397           ┆ 81      ┆ false      ┆ 0.0034          ┆ 0.9358  ┆ 0.1747      ┆ 1.0000 ┆ 0.4475 │
│ sessions/week-05/etfs ┆ market_state            ┆ baseline_uge         ┆ 0.3725    ┆ 0.0382           ┆ 81      ┆ false      ┆ 0.0004          ┆ 0.8997  ┆ 0.1841      ┆ 1.0000 ┆ 0.4475 │
│ sessions/week-05/etfs ┆ heavier_penalty         ┆ baseline_uge         ┆ 0.3693    ┆ 0.0350           ┆ 81      ┆ false      ┆ 0.0004          ┆ 0.8784  ┆ 0.1899      ┆ 1.0000 ┆ 0.4475 │
│ etfs                  ┆ close_to_close          ┆ baseline_uge         ┆ 0.4767    ┆ 0.1425           ┆ 81      ┆ false      ┆ 0.0023          ┆ 0.6064  ┆ 0.2721      ┆ 1.0000 ┆ 0.5987 │
│ etfs                  ┆ mark_inverse_volatility ┆ allocator_code_check ┆ 0.4449    ┆ 0.1106           ┆ 81      ┆ false      ┆ 0.0007          ┆ 0.4119  ┆ 0.3402      ┆ 1.0000 ┆ 0.7017 │
│ sessions/week-08/etfs ┆ turnover_0.1            ┆ baseline_okt19       ┆ 0.4204    ┆ 0.0861           ┆ 81      ┆ false      ┆ 0.0010          ┆ 0.3245  ┆ 0.3728      ┆ 1.0000 ┆ 0.7020 │
│ etfs                  ┆ cae_linear              ┆ baseline_okt19       ┆ 0.3389    ┆ 0.0047           ┆ 81      ┆ false      ┆ 0.0009          ┆ 0.2979  ┆ 0.3829      ┆ 1.0000 ┆ 0.7020 │
│ etfs                  ┆ trend_252               ┆ baseline_uge         ┆ 0.4424    ┆ 0.1081           ┆ 81      ┆ false      ┆ 0.0007          ┆ 0.1821  ┆ 0.4278      ┆ 1.0000 ┆ 0.7395 │
│ etfs                  ┆ tabm                    ┆ baseline_okt19       ┆ 0.2848    ┆ -0.0495          ┆ 81      ┆ false      ┆ 0.0003          ┆ 0.0882  ┆ 0.4648      ┆ 1.0000 ┆ 0.7395 │
│ etfs                  ┆ lstm_1                  ┆ baseline_okt19       ┆ 0.2970    ┆ -0.0372          ┆ 81      ┆ false      ┆ 0.0002          ┆ 0.0738  ┆ 0.4706      ┆ 1.0000 ┆ 0.7395 │
│ etfs                  ┆ cae                     ┆ baseline_okt19       ┆ 0.3041    ┆ -0.0301          ┆ 81      ┆ false      ┆ -0.0003         ┆ -0.1197 ┆ 0.5476      ┆ 1.0000 ┆ 0.8214 │
│ sessions/week-08/etfs ┆ tight_trailing_stop     ┆ baseline_okt19       ┆ 0.4202    ┆ 0.0859           ┆ 81      ┆ false      ┆ -0.0009         ┆ -0.3248 ┆ 0.6273      ┆ 1.0000 ┆ 0.8942 │
│ sessions/week-08/etfs ┆ trailing_5              ┆ baseline_okt19       ┆ 0.3497    ┆ 0.0154           ┆ 81      ┆ false      ┆ -0.0011         ┆ -0.4372 ┆ 0.6690      ┆ 1.0000 ┆ 0.8942 │
│ etfs                  ┆ vol_21                  ┆ baseline_uge         ┆ 0.1774    ┆ -0.1569          ┆ 81      ┆ false      ┆ -0.0025         ┆ -0.6944 ┆ 0.7563      ┆ 1.0000 ┆ 0.8942 │
│ etfs                  ┆ ipca                    ┆ baseline_okt19       ┆ 0.1645    ┆ -0.1698          ┆ 81      ┆ false      ┆ -0.0021         ┆ -0.8131 ┆ 0.7919      ┆ 1.0000 ┆ 0.8942 │
│ sessions/week-08/etfs ┆ drawdown_brake          ┆ baseline_okt19       ┆ 0.2773    ┆ -0.0570          ┆ 81      ┆ false      ┆ -0.0015         ┆ -0.8445 ┆ 0.8008      ┆ 1.0000 ┆ 0.8942 │
│ sessions/week-08/etfs ┆ volatility_target       ┆ baseline_okt19       ┆ 0.3062    ┆ -0.0281          ┆ 81      ┆ false      ┆ -0.0011         ┆ -0.8673 ┆ 0.8071      ┆ 1.0000 ┆ 0.8942 │
│ sessions/week-08/etfs ┆ position_cap_0.075      ┆ baseline_okt19       ┆ 0.3343    ┆ 0.0000           ┆ 81      ┆ false      ┆ -0.0010         ┆ -0.8943 ┆ 0.8144      ┆ 1.0000 ┆ 0.8942 │
│ sessions/week-08/etfs ┆ stop_5                  ┆ baseline_okt19       ┆ 0.2608    ┆ -0.0734          ┆ 81      ┆ false      ┆ -0.0015         ┆ -0.9344 ┆ 0.8250      ┆ 1.0000 ┆ 0.8942 │
│ etfs                  ┆ nbeats                  ┆ baseline_okt19       ┆ 0.0149    ┆ -0.3193          ┆ 81      ┆ false      ┆ -0.0040         ┆ -0.9944 ┆ 0.8400      ┆ 1.0000 ┆ 0.8942 │
│ etfs                  ┆ stop_loss               ┆ baseline_uge         ┆ 0.1843    ┆ -0.1499          ┆ 81      ┆ false      ┆ -0.0020         ┆ -1.7203 ┆ 0.9573      ┆ 1.0000 ┆ 0.9762 │
│ sessions/week-08/etfs ┆ trailing_stop           ┆ baseline_okt19       ┆ 0.0236    ┆ -0.3107          ┆ 81      ┆ false      ┆ -0.0039         ┆ -1.9817 ┆ 0.9762      ┆ 1.0000 ┆ 0.9762 │
└───────────────────────┴─────────────────────────┴──────────────────────┴───────────┴──────────────────┴─────────┴────────────┴─────────────────┴─────────┴─────────────┴────────┴────────┘
```

## 4. The bars at both counts and the deflated Sharpe (the course's cell 97)

```
shape: (2, 5)
┌────────────────────────┬─────┬────────┬────────────┬───────────┐
│ count                  ┆ m   ┆ bar    ┆ smallest_p ┆ below_bar │
│ ---                    ┆ --- ┆ ---    ┆ ---        ┆ ---       │
│ str                    ┆ i64 ┆ f64    ┆ f64        ┆ bool      │
╞════════════════════════╪═════╪════════╪════════════╪═══════════╡
│ every row              ┆ 83  ┆ 0.0006 ┆ 0.0312     ┆ false     │
│ trials the rule counts ┆ 33  ┆ 0.0015 ┆ 0.0312     ┆ false     │
└────────────────────────┴─────┴────────┴────────────┴───────────┘
best run by objective: longer_horizon (etfs) +0.6266 over 79 periods, autocorrelation -0.08
smallest paired p 0.0312 (lstm_24, etfs); Holm-adjusted 1.000
shape: (4, 6)
┌────────────────────────┬─────────┬────────────────────┬──────────────────┬────────────────────┬──────────────────┐
│ count                  ┆ k       ┆ bar_sampling_noise ┆ p_sampling_noise ┆ bar_trials_scatter ┆ p_trials_scatter │
│ ---                    ┆ ---     ┆ ---                ┆ ---              ┆ ---                ┆ ---              │
│ str                    ┆ f64     ┆ f64                ┆ f64              ┆ f64                ┆ f64              │
╞════════════════════════╪═════════╪════════════════════╪══════════════════╪════════════════════╪══════════════════╡
│ one trial (PSR)        ┆ 1.0000  ┆ 0.0000             ┆ 0.0408           ┆ 0.0000             ┆ 0.0000           │
│ effective rank         ┆ 2.3918  ┆ 0.2433             ┆ 0.0886           ┆ 0.1021             ┆ 0.0000           │
│ trials the rule counts ┆ 33.0000 ┆ 0.7600             ┆ 0.7755           ┆ 0.3188             ┆ 0.0000           │
│ every row              ┆ 83.0000 ┆ 0.8866             ┆ 0.9505           ┆ 0.3720             ┆ 0.0001           │
└────────────────────────┴─────────┴────────────────────┴──────────────────┴────────────────────┴──────────────────┘
```

## 5. The six readings of the best run (the course's cell 65)

Reality check, RAS and PBO use the monthly trials on the shared months, with `baseline_okt19` as
the benchmark.

```
best of 32 monthly trials on the 79 shared months +0.71; after RAS haircut -0.07; full bound -4.72; PBO over 70 splits
shape: (7, 4)
┌─────────────────────────────────┬─────────┬────────┬─────────┐
│ method                          ┆ count   ┆ bar    ┆ p_value │
│ ---                             ┆ ---     ┆ ---    ┆ ---     │
│ str                             ┆ f64     ┆ f64    ┆ f64     │
╞═════════════════════════════════╪═════════╪════════╪═════════╡
│ PSR, one trial                  ┆ 1.0000  ┆ 0.0000 ┆ 0.0408  │
│ DSR at the effective rank       ┆ 2.3918  ┆ 0.2433 ┆ 0.0886  │
│ DSR at the trial count          ┆ 33.0000 ┆ 0.7600 ┆ 0.7755  │
│ White's reality check against … ┆ 32.0000 ┆ null   ┆ 0.2835  │
│ RAS haircut, a year             ┆ 32.0000 ┆ 0.7798 ┆ null    │
│ RAS haircut and estimation ter… ┆ 32.0000 ┆ 5.4299 ┆ null    │
│ PBO, CSCV on 8 parts            ┆ 32.0000 ┆ null   ┆ 0.2429  │
└─────────────────────────────────┴─────────┴────────┴─────────┘
```

## 6. The condition against the record

The condition in `holdout/holdout_condition.md` has one clause: a variant must beat the baseline
at 5% under Holm over the trials **and** have a deflated Sharpe probability of at least 0.95 at the
same count. Otherwise the holdout stays sealed.

```
Holm at 33 trials: smallest adjusted p 1.000 (Bonferroni-bar 0.0015, smallest raw p 0.0312, lstm_24)
DSR for the best run at 33 trials: 0.224 (required 0.95)
no variant clears the first clause: the holdout stays sealed
wrote practice/week_09_own_ledger/summary.json
```

## Check

The course's contracts (cell 35), adapted to the holdout rows.

```
counting contracts hold
```

## Run note

Run on 24 November 2026, when the record held 83 rows and 33 trials under the rule. Three trials
added afterwards (26 and 28 November) bring it to 87 rows and 36 trials; the report and the README
use those counts. Nothing in the conclusion changes: no variant clears the first clause.
