import pandas as pd
from pathlib import Path

DATA = Path(r"D:\Developement\Data")

clean = pd.read_csv(DATA / "clean_invoices.csv", parse_dates=["invoice_date", "loaded_at"])
accounts = pd.read_csv(DATA / "accounts_paid.csv")

print(clean.head())

# Make paid: only the invoices where status is "paid"

paid = clean[clean["status"] == "paid"]
print(paid.head())

# paid["amount"] = pd.to_numeric(paid["amount"])

# Make known: total amount per vendor_id, from paid

known = (
    paid.groupby("vendor_id")
        .agg(known=("amount", "sum"))
        .reset_index()
)
print(known)

# Merge accounts with known on vendor_id

joined = pd.merge(accounts, known, on="vendor_id", how="left")
print(joined)

# Add a difference column and print the table
joined["difference"] = joined["total_paid"] - joined["known"]

joined["status"] = (joined["known"] - joined["total_paid"]).apply(
    lambda x: "Matched" if x == 0 else "Not Matched"
)

print(joined)

# .loc[which rows, which column]

# Label the amounts. Add an amount_source column with "original" for every row, then "missing" where amount is blank. 
# Do this before filling anything, or you won't know which rows were blank.

clean["amount_source"] = "original"

clean.loc[clean["amount"].isna(), "amount_source"] = "missing"

print(clean[clean["amount_source"] == "missing"])

# Check it's safe. Count V03's paid invoices with a blank amount. 
# Add an assert that it's exactly 1. 
# If two were blank, ₹24,500 would be their combined total, and we couldn't split it.
blank = clean[
    (clean["vendor_id"] == "V03") 
    & (clean["status"] == "paid") 
    & (clean["amount"].isna())
]
assert len(blank) == 1, "more than one blank"

# Get gap from joined: the difference value for V03
gap = joined.loc[joined["vendor_id"] == "V03", "difference"].iloc[0]
print(gap)

# Set INV-020's amount to gap
clean.loc[clean["invoice_no"] == "INV-020", "amount"] = gap

# Set INV-020's amount_source to "calculated"
clean.loc[clean["invoice_no"] == "INV-020", "amount_source"] = "calculated"

# Add needs_review: True when amount_source is not "original"
# clean["needs_review"] = False
# clean.loc[clean["amount_source"] == "calculated", "needs_review"] = True
clean["needs_review"] = clean["amount_source"] != "original"

# Only the rows where needs_review is True
print(clean[clean["needs_review"] == True])

# The new total of amount
print(clean["amount"].sum())

print(clean)

# Save clean as reconciled_invoices.csv in your Data folder, with index=False
clean.to_csv(DATA / "reconciled_invoices.csv", index=False)