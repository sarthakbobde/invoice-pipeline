import pandas as pd
from pathlib import Path

DATA = Path(r"D:\Developement\Data")
RAW_FILE = DATA / "raw_invoices.csv"
CLEAN_FILE = DATA / "clean_invoices.csv"

raw = pd.read_csv(RAW_FILE, dtype=str)

clean = raw.copy()

clean["loaded_at"] = pd.to_datetime(clean["loaded_at"], format="%d-%m-%Y %H:%M")

clean = (
    clean.sort_values("loaded_at")
         .drop_duplicates("invoice_no", keep="last")
)

#print(len(clean))

#clean.info()

#print(clean["status"].value_counts())

clean["status"] = clean["status"].str.strip().str.lower()

#print(clean["status"].value_counts())

clean["amount"] = pd.to_numeric(clean["amount"].str.replace(",", ""), errors="coerce")

#print(clean["amount"])

clean["invoice_date"] = pd.to_datetime(
    clean["invoice_date"], format="%d-%m-%Y", errors="coerce")

assert len(clean) == clean["invoice_no"].nunique(), "Duplicates Found"
assert clean["invoice_date"].notna().all(), "Some dates are missing"

print("Missing amounts: ", clean["amount"].isna().sum())

by_vendor_id = (
    clean.groupby("vendor_id")
        .agg(total_invoice = ("invoice_no", "count"))
        .reset_index()
        .sort_values("total_invoice", ascending=False)
)

#print(by_vendor_id)

clean.to_csv(CLEAN_FILE, index=False)

saved = pd.read_csv(CLEAN_FILE, parse_dates=["invoice_date", "loaded_at"]) # Aleady clean

print(saved.copy()["amount"].sum())

print(saved.copy()["invoice_date"].dt.month.unique())

assert len(saved) == len(clean), "Row count changed after saving"
assert saved["amount"].sum() == clean["amount"].sum(), "Total changed after saving"
print("Saved OK:", len(saved), "rows, total", saved["amount"].sum())

#print(clean["invoice_date"].head(10).tolist())
#print(clean["loaded_at"].head(3).tolist())