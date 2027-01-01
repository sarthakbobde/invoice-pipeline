amounts = ["11,500", "N/A", "35200", "", "12k"]

cleaned = []
bad = []

def clean_amount(amount):
    amount = amount.strip()
    
    if amount == "":
        return None
    
    amount = amount.replace(",", "")
    return float(amount)

for a in amounts:
    try:
        cleaned.append(clean_amount(a))
    except ValueError:
        bad.append(a)

assert clean_amount("11,500") == 11500.0
assert clean_amount(" 35200 ") == 35200.0
assert clean_amount("") is None

assert cleaned == [11500.0, 35200.0, None]
assert bad == ["N/A", "12k"]

print("All good")