# File: 06_file_handling/03_json_files.py
# Topic: JSON files - load into dicts, save back
# Run from anywhere:  python 06_file_handling/03_json_files.py

from pathlib import Path
# Path(__file__) = this file. .parent.parent = the main folder. So the code works from any folder.
DATA = Path(__file__).resolve().parent.parent / "data"
OUT = Path(__file__).resolve().parent.parent / "output"
OUT.mkdir(exist_ok=True)

import json

with open(DATA / "orders.json", encoding="utf-8") as f:
    orders = json.load(f)            # JSON text -> Python list of dicts
print("Orders:", len(orders))
print(orders[0])

# Bill of each order: items is a list of dicts
for o in orders:
    total = sum(item["qty"] * item["price"] for item in o["items"])
    coupon = o.get("coupon")         # some orders have no coupon key -> None
    print(o["order_id"], o["payment"], total, "coupon:", coupon)

# Payment methods used (set) and orders per method (dict)
methods = {o["payment"] for o in orders}
per_method = {}
for o in orders:
    per_method[o["payment"]] = per_method.get(o["payment"], 0) + 1
print("Methods:", methods)
print("Orders per method:", per_method)

with open(OUT / "orders_per_method.json", "w", encoding="utf-8") as f:
    json.dump(per_method, f, indent=2)    # Python dict -> JSON file
print("Saved orders_per_method.json")
