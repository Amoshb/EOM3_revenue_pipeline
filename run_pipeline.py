"""Run the store revenue pipeline: extract, transform, load, then check.

From this folder, in the JupyterLab terminal:  python run_pipeline.py
"""
from __future__ import annotations

from pipeline.checks import check_totals
from pipeline.db import get_engine
from pipeline.extract import extract_payments, extract_targets
from pipeline.load import load_table
from pipeline.settings import REPORT_END, REPORT_START, SCHEMA, TABLE
from pipeline.transform import add_targets, clean_payments, clean_targets, summarise_by_store_month


def main() -> None:
    engine = get_engine()

    payments = extract_payments(engine, REPORT_START, REPORT_END)
    targets = extract_targets()
    print("Extracted", len(payments), "payments and", len(targets), "target rows")

    summary = summarise_by_store_month(clean_payments(payments))
    report = add_targets(summary, clean_targets(targets))
    print(report.to_string(index=False))

    print("Loaded", load_table(report, TABLE, engine, SCHEMA), "rows into", TABLE)
    print("Totals match the source:", check_totals(engine, TABLE, SCHEMA, REPORT_START, REPORT_END))


if __name__ == "__main__":
    main()
