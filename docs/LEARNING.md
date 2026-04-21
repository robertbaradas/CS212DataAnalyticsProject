# Learning Plan: CS212 Final Project

This file is your personal study guide for understanding the project from scratch.
It contains three things:

1. The **master handoff prompt** you paste at the start of every new Claude Code session.
2. The **curriculum** (12 phases) with checkboxes to track progress.
3. A **short resume template** for when a session gets cut off mid-topic.

All three work together. Keep this file open while you learn.

---

## 1. Master handoff prompt

Paste this at the start of every new Claude Code session (or regular Claude.ai,
though Claude Code is strongly preferred because it can read your files). Fill
in the one `Phase 1: Python fundamentals — variables and types` placeholder near the bottom before sending.

> I am learning a CS212 Data Analytics final project from the ground up. My background:
>
> - **No Python experience.** Treat me as a total beginner. Define any syntax or library before you use it.
> - **No machine learning experience.** Explain every ML concept from first principles.
> - **No finance or statistics background.** Explain means, z-scores, returns, factors, etc. from scratch.
>
> The project repository is at:
>
> `C:\Users\bobby\Desktop\CS212\FinalProjectWorkspace\CodeRepo`
>
> You have read access via the Read tool. My learning progress is tracked in
> `CodeRepo/docs/LEARNING.md`. Please read that file first. It contains a curriculum
> with 12 phases and checkboxes showing which phases I have completed and notes
> from prior sessions.
>
> Rules for this session:
>
> 1. **Patient teacher mode.** Explain like I am coming in cold. Use analogies. Avoid jargon unless you define it.
> 2. **Short replies.** One concept per message. Short paragraphs. No walls of text.
> 3. **Check understanding.** After each concept, ask me something like "does this make sense before we move on?" or ask a small question to verify I got it.
> 4. **Do not advance** without my confirmation. If I say "not clear" or ask a follow-up, stay on the same concept and try a different angle.
> 5. **Use the repo.** When I ask about code, read the actual file with the Read tool. Do not invent generic examples that might not match my code.
> 6. **One topic per session.** Today's topic is: `Phase 1: Python fundamentals — variables and types`
>
> Begin by reading `docs/LEARNING.md`, telling me where we left off, and proposing
> a plan for this session.

---

## 2. Curriculum

12 phases, roughly in dependency order (each builds on the last). Check off as
you complete them. Add notes under each phase after the session, including
anything you want to remember or ask again later.

### Phase 1: Python fundamentals

- [ ] Variables, types (int, float, str, bool)
- [ ] Lists and dictionaries
- [ ] Functions and return values
- [ ] `if`, `for`, `while` control flow
- [ ] Imports and modules
- [ ] What a virtual environment is and why `.venv/` exists

**Notes:**

### Phase 2: Reading our code

Walk through `src/config.py` and `src/modeling.py` line by line.

- [ ] `config.py` (paths, `.env`, environment variables)
- [ ] `modeling.py` top: imports and type hints
- [ ] `prepare_xy`, `temporal_split`, `to_binary_label`
- [ ] `tune_xgb_classifier`, `tune_xgb_regressor`
- [ ] `fit_best`, `evaluate_classifier`, `evaluate_regressor`
- [ ] `shap_analysis`
- [ ] How dataclasses (like `TemporalSplit`, `ClassifierMetrics`) work

**Notes:**

### Phase 3: Data frames (Polars and pandas)

- [ ] What a DataFrame is (rows, columns, schema)
- [ ] Polars vs pandas (why the project uses both)
- [ ] Common operations: `filter`, `select`, `group_by`, `with_columns`, `join`
- [ ] Parquet vs CSV (why we save intermediate files as Parquet)

**Notes:**

### Phase 4: Statistics basics

- [ ] Mean and standard deviation
- [ ] Z-score (what Val_ZScore actually measures)
- [ ] Expanding-window versus rolling-window statistics
- [ ] Lookahead bias (why `.shift(1)` matters)
- [ ] Ordinary least squares (OLS) regression, intuition only
- [ ] Standard error and confidence intervals (why AUC 0.549 with 400 rows is uncertain)

**Notes:**

### Phase 5: Finance: returns and risk factors

- [ ] Raw return: how it is computed from prices
- [ ] Post-filing return windows (30/60/90 trading days)
- [ ] What "abnormal return" means and why we compute it
- [ ] The four Fama-French-Carhart factors (market, size, value, momentum)
- [ ] Why we control for them (separating signal from market drift)

**Notes:**

### Phase 6: Options and the Greeks (intuition only)

- [ ] Call options vs put options, in plain English
- [ ] Strike price, expiration, in-the-money
- [ ] The five Greeks (Delta, Gamma, Vega, Theta, Rho): what each one measures
- [ ] Val_ZScore's role: how unusual this company's option-exercise disclosure is versus its own history
- [ ] We do **not** need Black-Scholes math; the Greeks are already computed in the Kaggle CSV

**Notes:**

### Phase 7: SEC filings

- [ ] What the SEC does and what EDGAR is
- [ ] Form 4: individual insider transactions
- [ ] 10-K (annual) and 10-Q (quarterly) company reports
- [ ] XBRL: the machine-readable tagging system used in 10-K/10-Q
- [ ] The difference between the Kaggle dataset (XBRL, company-level) and sec-api.io (Form 4, per-transaction)

**Notes:**

### Phase 8: Machine learning basics

- [ ] Supervised learning: features vs target
- [ ] Training set vs test set, and why the split matters
- [ ] Classification (predict a label) vs regression (predict a number)
- [ ] Metrics: accuracy, precision, recall, ROC AUC, log loss, RMSE, R²
- [ ] Overfitting: what it means, how we detected it in our results
- [ ] Time-series cross-validation and why regular k-fold would leak

**Notes:**

### Phase 9: XGBoost

- [ ] What a decision tree is (a sequence of yes/no questions)
- [ ] Ensemble methods: many trees averaged together
- [ ] Gradient boosting: each new tree corrects the previous ones' errors
- [ ] Key XGBoost hyperparameters: depth, learning rate, number of trees, regularization
- [ ] Why XGBoost dominates on tabular data

**Notes:**

### Phase 10: Optuna

- [ ] What hyperparameter search is
- [ ] TPE sampler intuition (smarter than random search)
- [ ] What a "trial" is and what "objective" means
- [ ] How we used Optuna: 50 trials, each with 5-fold time-series CV

**Notes:**

### Phase 11: SHAP

- [ ] The question SHAP answers: "how much did each feature contribute to this prediction?"
- [ ] Shapley values: the game-theory origin (plain-English version)
- [ ] How to read a beeswarm plot (your earlier question was a head start)
- [ ] Mean-|SHAP| ranking and what "top feature" means
- [ ] Why SHAP values are in model-output units, not input units

**Notes:**

### Phase 12: Walk through notebooks 01 through 09

Spread this across 2-3 sessions. Pick one notebook per sitting.

- [ ] `01_ingest.ipynb` (load CSV, inspect schema)
- [ ] `02_form4_ingest.ipynb` (pull from sec-api.io)
- [ ] `03_form4_features.ipynb` (aggregate per ticker-date)
- [ ] `04_kaggle_features.ipynb` (filter XBRL metric)
- [ ] `05_returns.ipynb` (yFinance prices, forward returns)
- [ ] `06_abnormal_returns.ipynb` (four-factor residualization)
- [ ] `07_model_form4.ipynb` (6 configurations)
- [ ] `07_model_kaggle.ipynb` (6 configurations)
- [ ] `08_raw_returns_comparison.ipynb` (robustness check)
- [ ] `09_slice_investigation.ipynb` (subset hunting)

**Notes:**

---

## 3. Short "resume" template

If a session gets cut off or you want to come back later the same day,
use this shorter version to pick up quickly. It assumes you have already
been through the full handoff once in an earlier session.

> Continuing a learning session on my CS212 final project at
> `C:\Users\bobby\Desktop\CS212\FinalProjectWorkspace\CodeRepo`. My notes
> are in `docs/LEARNING.md` (please read first). We left off on
> **Phase `<N>`, topic `<X>`**, and I still want to understand `<what was unclear>`.
>
> Same rules as before: patient, short replies, check my understanding,
> do not advance without my confirmation, read files directly when
> explaining code.
>
> Continue where we left off.

---

## Tips for managing sessions

- **One topic per session.** Do not try to cover Phase 4 and Phase 5 in one sitting. Even if you have energy, the assistant's context window gets noisier as the conversation grows.
- **Keep replies short.** If the assistant starts writing walls of text, ask it to cut them shorter.
- **Save as you go.** After each session, come back to this file and write 2-4 bullet points in the Notes section of the phase you covered. Future you will thank present you.
- **When you get confused, say so.** The rule is the assistant cannot advance without your confirmation. Use that rule. "Not clear yet, can you try again with a different analogy" is a valid response.
- **Do not skip ahead.** You can learn Phase 11 (SHAP) without fully mastering Phase 9 (XGBoost), but you will get more out of it if you do them in order.
