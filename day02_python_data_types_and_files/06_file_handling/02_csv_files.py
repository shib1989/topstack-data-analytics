# File: 06_file_handling/02_csv_files.py
# Topic: CSV files - rows to lists and dicts
# Run from anywhere:  python 06_file_handling/02_csv_files.py

from pathlib import Path
# Path(__file__) = this file. .parent.parent = the main folder. So the code works from any folder.
DATA = Path(__file__).resolve().parent.parent / "data"
OUT = Path(__file__).resolve().parent.parent / "output"
OUT.mkdir(exist_ok=True)

import csv

# 1) csv.reader -> each row is a LIST of strings
with open(DATA / "customers_small.csv", newline="", encoding="utf-8") as f:
    reader = csv.reader(f)
    header = next(reader)               # first row = column names
    print("Columns:", header)
    first = next(reader)
    print("First row:", first)          # note: '29' is text, not a number!

# 2) csv.DictReader -> each row is a DICT (column name -> value). Much clearer.
customers = []
with open(DATA / "customers_small.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        row["Age"] = int(row["Age"])                        # convert types
        row["Total_Spend_INR"] = float(row["Total_Spend_INR"])
        customers.append(row)                               # list of dicts
print("Customers loaded:", len(customers))
print(customers[0])

# 3) Write a new CSV: customers who spent more than Rs 15,000
high = [c for c in customers if c["Total_Spend_INR"] > 15000]
with open(OUT / "high_spenders.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["Customer_ID", "Name", "Total_Spend_INR"])
    writer.writeheader()
    for c in high:
        writer.writerow({k: c[k] for k in ["Customer_ID", "Name", "Total_Spend_INR"]})
print("High spenders saved:", len(high))
