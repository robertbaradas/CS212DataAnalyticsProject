"""One-shot script to generate notebooks/01_ingest.ipynb. Safe to rerun."""
from pathlib import Path

import nbformat as nbf
from nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook

nb = new_notebook()

nb.cells = [
    new_markdown_cell(
        "# 01 - Data ingest smoke test\n"
        "\n"
        "Purpose: confirm the S&P 500 institutional signals CSV loads "
        "cleanly with Polars, inspect its schema, and verify the row "
        "count, date range, and ticker count match project expectations "
        "(approximately 700K rows, 503 tickers, 2003 through 2026).\n"
        "\n"
        "No cleaning or feature engineering in this notebook. This is "
        "the first green light before any pipeline work."
    ),
    new_code_cell(
        "import sys\n"
        "from pathlib import Path\n"
        "\n"
        "_notebook_dir = Path.cwd()\n"
        "_project_root = _notebook_dir.parent if _notebook_dir.name == \"notebooks\" else _notebook_dir\n"
        "if str(_project_root) not in sys.path:\n"
        "    sys.path.insert(0, str(_project_root))\n"
        "\n"
        "import polars as pl\n"
        "from src import config"
    ),
    new_code_cell(
        "print(\"Project root:       \", config.PROJECT_ROOT)\n"
        "print(\"SEC filings CSV:    \", config.SEC_FILINGS_CSV)\n"
        "print(\"CSV exists:         \", config.SEC_FILINGS_CSV.exists())\n"
        "print(\"CSV size (MB):      \", round(config.SEC_FILINGS_CSV.stat().st_size / 1e6, 1))\n"
        "print(\"FRED_API_KEY loaded:\", bool(config.FRED_API_KEY))"
    ),
    new_code_cell(
        "lf = pl.scan_csv(config.SEC_FILINGS_CSV)\n"
        "schema = lf.collect_schema()\n"
        "print(f\"Columns: {len(schema)}\")\n"
        "for name, dtype in schema.items():\n"
        "    print(f\"  {name}: {dtype}\")"
    ),
    new_code_cell(
        "n_rows = lf.select(pl.len()).collect().item()\n"
        "print(f\"Rows: {n_rows:,}\")\n"
        "lf.head(5).collect()"
    ),
    new_code_cell(
        "null_counts = lf.null_count().collect()\n"
        "null_counts"
    ),
    new_code_cell(
        "col_names = list(schema.names())\n"
        "date_candidates = [c for c in col_names if any(k in c.lower() for k in [\"date\", \"period\", \"quarter\", \"filed\"])]\n"
        "id_candidates = [c for c in col_names if any(k in c.lower() for k in [\"ticker\", \"symbol\", \"cik\"])]\n"
        "print(\"Date column candidates:     \", date_candidates)\n"
        "print(\"Ticker/id column candidates:\", id_candidates)"
    ),
    new_markdown_cell(
        "## Findings\n"
        "\n"
        "(Fill in after first run.)\n"
        "\n"
        "## Next steps\n"
        "\n"
        "- `02_clean_zscore.ipynb`: recalculate `Val_ZScore` with an "
        "expanding window and `.shift(1)` to prevent lookahead bias.\n"
        "- `03_merge_returns.ipynb`: pull yFinance daily prices and "
        "`join_asof` with filing dates."
    ),
]

out = Path(__file__).resolve().parent.parent / "notebooks" / "01_ingest.ipynb"
nbf.write(nb, out)
print(f"Wrote {out}")
