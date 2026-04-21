"""One-shot script to generate notebooks/90_validate_sec_api.ipynb."""
from pathlib import Path

import nbformat as nbf
from nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook

nb = new_notebook()

nb.cells = [
    new_markdown_cell(
        "# 90 - Validate CSV against raw SEC filings (sec-api.io)\n"
        "\n"
        "Purpose: spot-check rows in the S&P 500 institutional signals CSV "
        "against the underlying SEC Form 4 filings (insider transactions) "
        "pulled directly from sec-api.io. This is a validation pass, not "
        "part of the main pipeline. Goal: confirm that the CSV's "
        "`Filing_Date` and option metadata (`Strike_Price`, "
        "`Time_to_Maturity`, transaction amounts) correspond to real "
        "filings, and flag systemic mismatches if any.\n"
        "\n"
        "The 90 prefix signals this is auxiliary to the main 01-08 "
        "pipeline and can be run (or skipped) independently."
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
        "from src import config\n"
        "\n"
        "if not config.SEC_API_KEY:\n"
        "    raise RuntimeError(\n"
        "        \"SEC_API_KEY is not set. Add it to CodeRepo/.env and restart the kernel.\"\n"
        "    )"
    ),
    new_code_cell(
        "from sec_api import InsiderTradingApi\n"
        "\n"
        "insider_api = InsiderTradingApi(api_key=config.SEC_API_KEY)"
    ),
    new_markdown_cell(
        "## Pick a sample row from the CSV\n"
        "\n"
        "We load the full CSV, filter to a single ticker, and pick a "
        "filing date to investigate. Start with one well-known ticker "
        "to keep the first probe simple."
    ),
    new_code_cell(
        "df = pl.read_csv(config.SEC_FILINGS_CSV, try_parse_dates=True)\n"
        "print(\"Total rows:\", df.height)\n"
        "print(\"Unique tickers:\", df['Ticker'].n_unique())\n"
        "df.head(3)"
    ),
    new_code_cell(
        "SAMPLE_TICKER = \"AAPL\"\n"
        "\n"
        "ticker_rows = df.filter(pl.col(\"Ticker\") == SAMPLE_TICKER).sort(\"Filing_Date\")\n"
        "print(f\"Rows for {SAMPLE_TICKER}:\", ticker_rows.height)\n"
        "print(\"Date range:\", ticker_rows['Filing_Date'].min(), \"to\", ticker_rows['Filing_Date'].max())\n"
        "ticker_rows.head(5)"
    ),
    new_markdown_cell(
        "## Query sec-api.io for the same ticker\n"
        "\n"
        "First call prints the raw response structure so we can see what "
        "fields are available. Subsequent cells will parse specific "
        "fields once the shape is understood."
    ),
    new_code_cell(
        "query = {\n"
        "    \"query\": f\"issuer.tradingSymbol:{SAMPLE_TICKER}\",\n"
        "    \"from\": \"0\",\n"
        "    \"size\": \"5\",\n"
        "    \"sort\": [{\"filedAt\": {\"order\": \"desc\"}}],\n"
        "}\n"
        "\n"
        "response = insider_api.get_data(query)\n"
        "print(\"Top-level keys:\", list(response.keys()))\n"
        "print(\"Total filings matching query:\", response.get(\"total\"))\n"
        "print(\"Number returned:\", len(response.get(\"transactions\", [])))"
    ),
    new_code_cell(
        "import json\n"
        "\n"
        "if response.get(\"transactions\"):\n"
        "    print(json.dumps(response[\"transactions\"][0], indent=2)[:3000])\n"
        "else:\n"
        "    print(\"No transactions returned. Inspect response directly:\")\n"
        "    print(json.dumps(response, indent=2)[:3000])"
    ),
    new_markdown_cell(
        "## Cross-reference a single filing date\n"
        "\n"
        "Once the response structure is understood from the cell above, "
        "adapt the parsing below to extract `filedAt`, `periodOfReport`, "
        "and any option-transaction details (strike price, expiration), "
        "then compare against the CSV rows for the same ticker near that "
        "date.\n"
        "\n"
        "This cell is intentionally left as a template. Fill in the "
        "field names after the first run reveals the schema."
    ),
    new_code_cell(
        "# TEMPLATE - adapt field names after inspecting the response above\n"
        "#\n"
        "# for txn in response[\"transactions\"]:\n"
        "#     print(txn[\"filedAt\"], txn[\"periodOfReport\"], txn.get(\"nonDerivativeTable\"), txn.get(\"derivativeTable\"))\n"
        "#\n"
        "# Then filter the CSV to the same date range and compare counts / strike prices / transaction amounts."
    ),
    new_markdown_cell(
        "## Findings\n"
        "\n"
        "(Fill in after exploratory runs.)\n"
        "\n"
        "Record here:\n"
        "- Do `Filing_Date` values in the CSV align with `filedAt` or "
        "`periodOfReport` in the raw filings?\n"
        "- Do `Strike_Price` and `Time_to_Maturity` in the CSV correspond "
        "to fields on the derivative transactions?\n"
        "- Across a handful of tickers, how often does the CSV's row "
        "count roughly match the raw Form 4 count for the same window?\n"
        "- Any systemic gap (missing quarters, truncation, encoding "
        "issues) worth flagging before downstream modeling?"
    ),
]

out = Path(__file__).resolve().parent.parent / "notebooks" / "90_validate_sec_api.ipynb"
nbf.write(nb, out)
print(f"Wrote {out}")
