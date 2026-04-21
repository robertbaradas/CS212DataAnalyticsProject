# data/interim/

Partially processed data produced by the pipeline. Intermediate artifacts
that are expensive to recompute (for example, joined SEC filings with
yFinance returns before feature engineering) are cached here.

Anything in this folder must be reproducible from `data/raw/` plus code
in `src/` and `notebooks/`. If it cannot be regenerated, it does not
belong here; it belongs in `data/raw/`.

## Git

Contents are not tracked, except this README.
