# Insider Signal Detection in SEC Filings - CS212 Final Project

**Course:** CS212 Data Analytics for Business
**Author:** Bobby
**Status:** In progress

## Thesis

Do patterns in publicly available SEC insider-related disclosures predict
excess returns for an outside investor after controlling for the
Fama-French-Carhart four factors? This study compares two signal sources:

1. Quarterly company-level option-exercise disclosures from 10-K and 10-Q
   XBRL filings (the S&P 500 Kaggle panel, 2003 through 2026).
2. Individual open-market purchase transactions (Form 4 code P) pulled
   from sec-api.io.

Each is fed through a parallel adapter into a shared modeling pipeline,
and the two are evaluated side by side across 30, 60, and 90-day
post-filing return windows. A null result on one or both sources is an
acceptable outcome if the methodology is sound.

## Data Sources

| Source | Role | Location |
|---|---|---|
| **Kaggle S&P 500 institutional signals** | Required dataset; produces the XBRL-level feature set including Val_ZScore | `../StaticDatasets/SP500SignalsDataset/` |
| **sec-api.io Form 3/4/5** | Per-transaction insider data; filtered to code P open-market purchases | Pulled at runtime into `data/raw/form4/` |
| **yFinance** | Daily adjusted OHLCV; supplies post-filing return windows | Pulled at runtime |
| **Ken French Data Library (Dartmouth)** | Fama-French-Carhart four-factor series for abnormal-return controls | Downloaded to `../StaticDatasets/` (pending) |

Raw data is not committed to this repository. See `data/raw/README.md`.

## Architecture

A deliberate two-adapter design so the same modeling code runs on both
signal sources:

```
Kaggle CSV  -----> kaggle_adapter  -----\
                                         >-- shared_features --> model
sec-api.io  -----> form4_adapter   -----/
```

Each adapter emits a standardized feature frame keyed on `(ticker, date)`.
Downstream, the same pipeline handles feature engineering, return
alignment, training, tuning, and explanation, independent of source.

## Pipeline

1. **Ingest.** Kaggle adapter reads the CSV; Form 4 adapter queries
   sec-api.io for code-P transactions across the S&P 500 and date range.
2. **Align returns.** For each (ticker, date) row, pull yFinance prices
   and compute raw post-filing returns at 30, 60, and 90 days.
3. **Compute abnormal returns.** Regress raw returns on the
   Fama-French-Carhart four factors (market, size, value, momentum).
   Use residuals as the target.
4. **Feature engineering.** Per adapter. The Kaggle adapter exposes
   Val_ZScore alongside Greeks, Prob_ITM, Alpha_Signal, Leverage_Ratio,
   and sector encoding. The Form 4 adapter exposes transaction-level
   features (share count, dollar value, role of filer, cluster signals).
5. **Model.** XGBoost trained in two framings: classifier (sign of
   abnormal return) and regressor (magnitude). `TimeSeriesSplit` for
   cross-validation to preserve temporal integrity.
6. **Tune.** Optuna over XGBoost's hyperparameters with early stopping.
7. **Explain.** SHAP values for per-feature and per-prediction
   attribution. Comparison of SHAP rankings across the two adapters to
   see whether the same features matter in both.

## Evaluation

- **Classification:** accuracy, precision, recall, ROC AUC.
- **Regression:** RMSE on abnormal-return residuals.
- **Substantive test:** are predicted excess returns statistically
  distinguishable from zero after four-factor controls?
- **Comparison:** side-by-side performance of the Kaggle adapter and
  the Form 4 adapter on the same outcome variable and windows.

## Project Structure

```
data/           Raw -> interim -> processed (not tracked in Git)
notebooks/      Numbered exploration and pipeline notebooks
src/            Reusable modules imported by notebooks
models/         Saved model artifacts (not tracked in Git)
reports/        Final report + figures
tests/          Unit tests for src/ modules
tools/          One-shot generator scripts (notebook scaffolds)
```

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Secrets are read from a local `.env` file. See `.env.example` for the
variables required.

## Key Design Principles

- **Temporal integrity.** Every feature at time t must have been
  knowable at time t. Post-filing returns are measured from t+1. No
  lookahead, ever.
- **Reproducibility.** Raw data is read-only. All derivations live in
  `src/` and are driven by notebooks.
- **Feature discipline.** Favor a smaller, well-justified feature set
  over high-dimensional inputs.
- **Honest benchmarking.** Abnormal returns after four-factor controls
  are the substantive bar, not raw returns or buy-and-hold alone.
- **Parallel adapters, shared pipeline.** The modeling code is
  source-agnostic; swapping or adding a signal source does not require
  rewriting the model.
