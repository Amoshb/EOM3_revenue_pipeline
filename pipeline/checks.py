"""Checks: compare what was loaded with its source."""
from __future__ import annotations

import pandas as pd
from sqlalchemy import text
from sqlalchemy.engine import Engine

from pipeline.db import is_postgres
from pipeline.settings import FALLBACK_PAYMENTS_CSV

SOURCE_TOTALS_SQL = """
SELECT SUM(amount) AS revenue, COUNT(*) AS payments
FROM main.payment
WHERE payment_date >= :start
  AND payment_date < CAST(:end AS date) + 1
"""


def source_totals(engine: Engine, start: str, end: str) -> tuple[float, int]:
    """Revenue and number of payments in the source for the whole report period."""
    if is_postgres(engine):
        totals = pd.read_sql(text(SOURCE_TOTALS_SQL), engine, params={"start": start, "end": end})
        return round(float(totals["revenue"][0]), 2), int(totals["payments"][0])
    payments = pd.read_csv(FALLBACK_PAYMENTS_CSV, parse_dates=["payment_date"])
    days = payments["payment_date"].dt.normalize()
    in_period = (days >= start) & (days <= end)
    return round(float(payments.loc[in_period, "amount"].sum()), 2), int(in_period.sum())


def loaded_totals(engine: Engine, table: str, schema: str) -> tuple[float, int]:
    """Revenue and number of payments in the table the pipeline loaded."""
    name = f"{schema}.{table}" if is_postgres(engine) else table
    totals = pd.read_sql(f"SELECT SUM(revenue) AS revenue, SUM(payments) AS payments FROM {name}",
                         engine)
    return round(float(totals["revenue"][0]), 2), int(totals["payments"][0])


def check_totals(engine: Engine, table: str, schema: str, start: str, end: str) -> bool:
    """Do the loaded totals match the source? Prints both."""
    loaded = loaded_totals(engine, table, schema)
    source = source_totals(engine, start, end)
    print(f"Loaded: £{loaded[0]:,.2f} from {loaded[1]:,} payments")
    print(f"Source: £{source[0]:,.2f} from {source[1]:,} payments")
    return loaded == source
