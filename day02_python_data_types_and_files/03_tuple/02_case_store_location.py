# File: 03_tuple/02_case_store_location.py
# Topic: Case: store GPS location -> why a TUPLE
# Run from anywhere:  python 03_tuple/02_case_store_location.py

# A location is always exactly 2 values (lat, lon) and must never change by mistake.
chinsurah_store = (22.90, 88.39)
salt_lake_store = (22.58, 88.41)

# Tuples can be dictionary KEYS (lists cannot). Map location -> store name:
stores = {chinsurah_store: "Chinsurah", salt_lake_store: "Salt Lake"}
print(stores[(22.58, 88.41)])

# WHY NOT a list?  A list can be changed, so Python does not allow it as a key.
try:
    bad = {[22.90, 88.39]: "Chinsurah"}
except TypeError as e:
    print("List as key error:", e)

# Tuples can also go inside a set: unique delivery points
deliveries = [(22.90, 88.39), (22.58, 88.41), (22.90, 88.39)]
print("Unique delivery points:", set(deliveries))
