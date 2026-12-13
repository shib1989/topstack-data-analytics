# File: 05_dict/03_case_customer_record_json.py
# Topic: Case: a customer record / JSON -> why a DICT
# Run from anywhere:  python 05_dict/03_case_customer_record_json.py

import json
# Real records have NAMED fields. A dict keeps the name with each value.
record = {
    "customer_id": "C0042",
    "name": "Riya Sen",
    "address": {"city": "Howrah", "pin": "711101"},     # dict inside dict
    "orders": ["O5007", "O5012"],                        # list inside dict
    "has_app": True,
    "income": None,
}
print(record["address"]["city"])
print("Number of orders:", len(record["orders"]))

# This is exactly what JSON looks like (Day 1, Semi_Structured sheet):
text = json.dumps(record, indent=2)
print(text)

# WHY NOT a list?  ["C0042", "Riya Sen", "Howrah", ...] -> is position 2 the city or the PIN?
# With a dict, record["address"]["pin"] says what it is.
