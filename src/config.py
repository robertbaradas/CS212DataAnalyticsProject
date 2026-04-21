import os
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent
WORKSPACE_ROOT = PROJECT_ROOT.parent

load_dotenv(PROJECT_ROOT / ".env")

FRED_API_KEY = os.environ["FRED_API_KEY"]
SEC_API_KEY = os.environ.get("SEC_API_KEY") or None

RAW_DATA_DIR = WORKSPACE_ROOT / "StaticDatasets" / "SP500SignalsDataset"
SEC_FILINGS_CSV = RAW_DATA_DIR / "SP500_Institutional_Signals.csv"
