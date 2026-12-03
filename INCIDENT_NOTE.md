# Incident note: store revenue pipeline

**Your name:Amosh Balami**

**Date:03/12/2026**

## Summary

The report contained duplicate records, missing payments, incorrect revenue totals and missing finance targets due to faults in the extraction, transformation and loading stages. All six pipeline faults have now been fixed, and two consecutive runs produced the correct revenue of £60,797.86 from 14,414 payments across six rows. All seven tests are passing.



## Faults found


### Fault 1: Duplicated records on pipeline rerun 

- **Symptom:** Operations reported that all figures doubled after rerunning the pipeline. Revenue increased from £55,069.98 to £110,139.96.
- **Root cause:** In ```pipeline/load.py```, the loading function used ```if_exists="append"```, which inserted new records without removing existing ones. This caused duplicate records every time the pipeline ran.
- **Fix:**  Changed ```if_exists="append"``` to ```if_exists="replace"``` so that existing data is replaced rather than duplicated.
- **Prevention:** Run the pipeline twice and check that the number of rows, total revenue and payment count remain unchanged.

### Fault 2: Incorrect end-date filtering

- **Symptom:** Store 1's manager reported that April's revenue was approximately £3,000 lower than expected. The pipeline extracted 13,103 payments instead of 14,414.
- **Root cause:**  In `pipeline/extract.py`, the `extract_payments()` function used ```payment_date <= :end```. As payment dates contain timestamps, this excluded payments made after midnight on 30 April.
- **Fix:**  Changed the SQL filter to ```payment_date < CAST(:end AS date) + INTERVAL '1 day'``` to include all payments made on the final day. The extraction now returns all 14,414 payments.
- **Prevention:** Add a date boundary test to ensure payments throughout the final day are included and payments from the following day are excluded.

### Fault 3: Incorrect handling of missing values

- **Symptom:** Customer services reported that the report showed zero payments for unreturned rentals. The pipeline was also missing one payment worth £3.99.
- **Root cause:** In `pipeline/transform.py`, the `clean_payments()` function used `dropna()` without specifying a subset of columns. This removed valid payments with a missing `return_date`, even though a missing return date indicates an unreturned rental.
- **Fix:** Added a subset to `dropna()` to check only essential columns, allowing payments with missing return dates to be retained.
- **Prevention:**  Add a test to ensure that payments with missing return dates are retained and correctly flagged as unreturned.

### Fault 4: Incorrect date format

- **Symptom:** Fiance reported that monthly revenue targets were missing from the report.
- **Root cause:**  In `pipeline/transform.py`, the `clean_targets()` function used `pd.to_datetime()` without specifying the date format. This caused UK-formatted dates to be interpreted incorrectly, resulting in mismatched months when merging revenue and targets.
- **Fix:** Added a ```format="%d/%m/%Y"``` to `pd.to_datetime()` to correctly interpret finance's dates.
- **Prevention:**  Added a regression test to verify that UK-formatted dates are converted to the correct reporting month.

### Fault 5: Incorrect store ID extraction

- **Symptom:** Finance reported missing revenue targets. Store 2's February and March targets were missing from the report.
- **Root cause:**  In `pipeline/transform.py`, the `clean_targets()` function used a regex pattern that only recognised the format Store 2, failing to recognise other formats such as store 2 and STORE-02.
- **Fix:** Changed the regex from ```r"Store (\d)"``` to ```r"(\d+)"``` to extract the store number regardless of capitalisation or separators.
- **Prevention:**  Add a regression test to ensure different store name formats are correctly converted into their corresponding store IDs.

### Fault 6: Duplicate finance targets

- **Symptom:** Finance reported that Store 2's April target had been resubmitted. The pipeline kept both targets, causing duplicate revenue records and inflated revenue and payment totals.
- **Root cause:**  In `pipeline/transform.py`, the `clean_targets()` function did not handle multiple target submissions for the same store and month. This caused duplicate matches during the merge in `add_targets()`.
- **Fix:** Converted the submission dates to datetime, sorted the records by submission date and used `drop_duplicates()` on `store_id` and `month`, keeping the latest submission.
- **Prevention:** Add a regression test to ensure that only the most recent target submission is retained for each store and month.

### Fault 7: Outdated Streamlit dashboard (Stretch task)

- **Symptom:** Store 2's manager reported that the dashboard only displayed data up to March.
- **Root cause:**  In `app.py`, the dashboard reads from a static CSV snapshot instead of the database table updated by the pipeline.
- **Fix:** Replace `pd.read_csv()` with `pd.read_sql()` to retrieve the latest report from the database.
- **Prevention:** Check that the dashboard displays the latest reporting month after running the pipeline.

## Checks after the fixes

Paste the last lines that `python run_pipeline.py` prints on its second run, and the summary line
from `pytest`.

```
Loaded 6 rows into ab_store_monthly_revenue
Loaded: £60,797.86 from 14,414 payments
Source: £60,797.86 from 14,414 payments
Totals match the source: True


============================================================================================================================ 7 passed in 1.25s =============================================================================================================================
```

## Anything still open

The Streamlit dashboard still reads from a static CSV snapshot rather than the updated database table. The fault has been identified but not fixed.
