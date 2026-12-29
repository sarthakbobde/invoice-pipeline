# Invoice pipeline

Turns a messy invoice file into a clean, checked one. All data is made up.

| Script | What it does |
| --- | --- |
| `explore_duplicates.py` | Finds repeated invoices and counts invoices per vendor, using SQL in DuckDB |
| `clean_invoices.py` | Keeps the latest version of each invoice, cleans status, amount and dates, checks the result, saves it and checks the saved file |

## Run it

```powershell
python -m venv .venv
.\.venv\Scripts\pip install -r requirements.txt
.\.venv\Scripts\python clean_invoices.py
```

The scripts read `raw_invoices.csv` and `vendors.csv` from `D:\Developement\Data`. To use another folder, change `DATA` in `clean_invoices.py` and the file paths in `explore_duplicates.py`. CSV files are not stored in Git.
