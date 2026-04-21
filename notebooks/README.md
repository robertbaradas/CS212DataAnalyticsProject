# notebooks/

Exploratory and pipeline notebooks. Notebooks serve as the workflow layer
for this project: they orchestrate ingestion, feature engineering,
modeling, and reporting by importing helpers from `src/`.

## Naming convention

Prefix notebooks with a two-digit stage number so execution order is
obvious from the file listing:

- `01_ingest.ipynb`
- `02_clean_zscore.ipynb`
- `03_merge_returns.ipynb`
- `04_features.ipynb`
- `05_model.ipynb`
- `06_tune_optuna.ipynb`
- `07_shap.ipynb`
- `08_backtest.ipynb`

Numbers may be reused during exploration (`04a_`, `04b_`). Final numbered
series should execute cleanly top-to-bottom.

## Discipline

Notebooks may contain narrative and figures, but any function longer
than a few lines or reused across notebooks moves to `src/`. Notebooks
should read like a report, not a codebase.
