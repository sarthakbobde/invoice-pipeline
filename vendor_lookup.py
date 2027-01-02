from pathlib import Path
import duckdb

con = duckdb.connect()

DATA = Path(r"D:\\Developement\\Data\\raw_invoices.csv")

ACCESS = {"priya": ["V01", "V02"], "arjun": ["V03"]}

def get_invoices(user, vendor_id):
    if vendor_id not in ACCESS.get(user, []):
        raise PermissionError(f"{user} can't see {vendor_id}")

    return con.execute(
        "SELECT * FROM read_csv(?) WHERE vendor_id = ?",
        [str(DATA), vendor_id]
    ).fetchall()
    
assert len(get_invoices("priya", "V02")) == 3

for user in ["arjun", "stranger"]:
    blocked = False
    try:
        get_invoices(user, "V02")
    except PermissionError:
        blocked = True
    assert blocked

print("All good")