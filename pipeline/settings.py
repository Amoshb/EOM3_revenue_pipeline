"""Settings for the store revenue pipeline: the report period, file paths and table name."""
from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(override=True)                                   # reads .env into os.environ

# The report covers whole months: 1 February to 30 April 2007
REPORT_START = "2007-02-01"
REPORT_END = "2007-04-30"

ROOT = Path(__file__).resolve().parent.parent
TARGETS_CSV = ROOT / "data" / "targets" / "store_targets_2007.csv"
FALLBACK_PAYMENTS_CSV = ROOT / "data" / "fallback" / "payments.csv"
FALLBACK_DB = ROOT / "data" / "output" / "pipeline.db"

SCHEMA = "ade_1"
TABLE = os.environ.get("MY_PREFIX", "xx_") + "store_monthly_revenue"
