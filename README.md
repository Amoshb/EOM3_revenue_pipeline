# Module 3 end of module challenge: fix the store revenue pipeline

**Individual · 2 hours · scored out of 100 · pass mark 60**

## The situation

You are the data engineer on call this morning. A pipeline runs every night for the store managers.
It does four things:

1. **Extracts** every payment from the DVD rental database (`main` schema) and finance's monthly
   targets from a CSV file.
2. **Transforms** them into one row per store and month: revenue, number of payments, payments for
   rentals that haven't been returned yet, the target, and revenue as a percentage of target.
3. **Loads** the result into your table, `ade_1.<your initials>_store_monthly_revenue`.
4. **Checks** that the totals in the table match the source.

A Streamlit dashboard, `app.py`, shows the table to the store managers.

The code is laid out the way you built it in Python for Pipelines: one module per stage in the
`pipeline` folder, and `run_pipeline.py` to run them in order.

## This morning's messages

> **Operations, 07:45.** The nightly job timed out, so we reran it at 07:30. Since the rerun, every
> figure in the table is double what it was yesterday.

> **Finance, 08:20.** We sent targets for both stores for February, March and April. The report
> doesn't show a single target.

> **Finance, 08:25.** Reminder: we resubmitted store 2's April target on 10 April. The later
> submission replaces the earlier one.

> **Store 1 manager, 08:40.** April is about £3,000 below what our tills recorded.

> **Customer services, 09:05.** The report says there were no payments for unreturned rentals in any
> month. We know a film rented from store 2 in March has never come back.

> **Store 2 manager, 09:15 (stretch).** I reran the dashboard and it still stops at March.

**Known-good figures from finance's till system**, 1 February to 30 April 2007:
**£60,797.86 from 14,414 payments**, across 6 rows (2 stores × 3 months), each with a target.
Every payment counts: a total that is out by a few pounds is still wrong.

## Your tasks

1. **Find and fix the faults** behind the messages. They are in the code, not the data: don't edit
   anything in `data/`, because finance will keep sending its file in the same form, and don't change
   the report period in `pipeline/settings.py`. The stretch message is about `app.py`.
2. **Finish at least two of the unfinished tests** in `tests/test_transform.py`. Each one should
   fail on the code as you received it and pass on your fixed code.
3. **Write the incident note** in `INCIDENT_NOTE.md`: symptom, root cause, fix and prevention for
   every fault you fixed.
4. **Commit as you go**, ideally one commit per fix, and **push** to your fork before the end,
   from the terminal or GitHub Desktop.

Some faults hide others. When you fix one, run the pipeline again and look at the output afresh.

**Tip:** to check a regular expression before you put it in the code, try it on
[regex101.com](https://regex101.com) (choose the **Python** flavour on the left) or
[pythex.org](https://pythex.org). Paste the pattern and a few test strings, and the site shows what
matches and what each capture group returns.

## Set up (about 10 minutes)

1. On GitHub, fork this repository to your own account. Your fork must be **public**, because your
   trainer marks it from its URL. A fork of this repository is public automatically, so leave it
   that way.

   Clone your fork into your `df-data-engineering` folder, either with GitHub Desktop or in the
   JupyterLab terminal:

       git clone <your fork's URL>

   Then, in the JupyterLab terminal, go into the folder (every command below runs from there):

       cd eom-revenue-pipeline

2. Make your `.env` from the example, in the terminal (JupyterLab won't create files whose names
   start with a dot). Fill in the same details you use in DBeaver, and your initials as `MY_PREFIX`,
   such as `jd_`. One `NAME=value` per line, no quotes.

   Windows: `copy .env.example .env` then `notepad .env`
   Mac: `cp .env.example .env` then `open -e .env`

   Check Git will ignore it. If this prints nothing, stop and ask your trainer:

       git check-ignore -v .env

3. Run the pipeline **twice**, and the tests once:

       python run_pipeline.py
       python run_pipeline.py
       pytest

   The packages are the ones from Python for Pipelines and the Streamlit workshop: pandas,
   SQLAlchemy, psycopg, python-dotenv, Streamlit and pytest. If an import fails, install the missing
   package the same way you did then.

**If the database is down,** the pipeline says it is using the offline fallback and carries on. It
reads a saved copy of the payments and writes to `data/output/pipeline.db` instead of `ade_1`.
Everything in this challenge works the same way offline, so keep going.

To open the dashboard: `streamlit run app.py`. Press Ctrl+C in the terminal to stop it.

## Debugging in a notebook (optional)

You may use a notebook to look at the data between stages, for example what `clean_targets()`
returns.

**Where to save it:** in the `eom-revenue-pipeline` folder itself, next to `run_pipeline.py`. In
JupyterLab's file browser, open that folder first, then choose File > New > Notebook. A notebook
anywhere else, including inside `pipeline/` or `tests/`, can't run `from pipeline... import ...` and
won't find your `.env`.

Put this in the first cell and run it before anything else:

```python
%load_ext autoreload
%autoreload 2
```

With it, when you save a change to a `.py` file, the next call to that function uses your new code,
with no kernel restart. A DataFrame you made before the change keeps its old values, so rerun the
cell that creates it.

Two rules:

- **Your fixes go in the `.py` files**, not in the notebook. Your trainer marks by running
  `python run_pipeline.py`, so a fix that only exists in a notebook cell doesn't count.
- **Commit your notebook** with the rest of your work. It shows your working.

## Suggested timing

| Time | What to do |
|---|---|
| 0:00–0:10 | Set up, run the pipeline twice, read the output |
| 0:10–1:20 | Find and fix the faults, committing after each one |
| 1:20–1:45 | Finish the tests, write the incident note |
| 1:45–2:00 | Run everything once more, then push and submit |

## How you will be marked

| Area | Points |
|---|---|
| Six faults behind the first five messages: a working fix (6) and the root cause in your incident note (4) | 60 |
| Two finished tests that fail on the original code and pass on yours (10 each) | 20 |
| The pipeline runs twice in a row and its totals match the known-good figures | 10 |
| Prevention points in the incident note, clear commits, and `.env` kept out of Git | 10 |
| **Total** | **100** |

The stretch fault in `app.py` is not scored. Fixing it shows your trainer how far you got.

## Rules

- Work on your own. You may use your notes, previous workshop materials, documentation
  (pandas, SQLAlchemy, Streamlit, Python) and regex testers such as regex101.com and pythex.org.
- This challenge is open-book. Feel free to make use of documentation, notes, previous workshop materials and regex testers, but remember to pay respect to the Digital Futures policies, including the Generative AI use policy.
- Submit your fork's URL [here](https://evolve.digitalfutures.com/mod/assign/view.php?id=2889)
