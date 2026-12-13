# File: 06_file_handling/04_mini_project_customer_summary.py
# Topic: Mini project: all four types + files together
# Run from anywhere:  python 06_file_handling/04_mini_project_customer_summary.py

from pathlib import Path
# Path(__file__) = this file. .parent.parent = the main folder. So the code works from any folder.
DATA = Path(__file__).resolve().parent.parent / "data"
OUT = Path(__file__).resolve().parent.parent / "output"
OUT.mkdir(exist_ok=True)

import csv, json

# Read the file into a LIST of DICTS
customers = []
with open(DATA / "customers_small.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        row["Total_Spend_INR"] = float(row["Total_Spend_INR"])
        customers.append(row)

# SET  -> which cities do we serve?
cities = {c["City"] for c in customers}

# DICT -> customers and spend per city
count_by_city, spend_by_city = {}, {}
for c in customers:
    city = c["City"]
    count_by_city[city] = count_by_city.get(city, 0) + 1
    spend_by_city[city] = spend_by_city.get(city, 0) + c["Total_Spend_INR"]

# TUPLE -> top customer as a fixed (name, spend) pair
top = max(customers, key=lambda c: c["Total_Spend_INR"])
top_customer = (top["Name"], top["Total_Spend_INR"])

# LIST -> app users, in file order
app_users = [c["Name"] for c in customers if c["Has_App"] == "True"]

summary = {
    "total_customers": len(customers),
    "cities": sorted(cities),
    "customers_per_city": count_by_city,
    "spend_per_city": {k: round(v, 2) for k, v in spend_by_city.items()},
    "top_customer": top_customer,
    "app_users": app_users,
}
with open(OUT / "customer_summary.json", "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2)

with open(OUT / "customer_report.txt", "w", encoding="utf-8") as f:
    f.write("CUSTOMER REPORT\n")
    f.write(f"Customers: {len(customers)}  Cities: {len(cities)}\n")
    for city in sorted(count_by_city):
        f.write(f"{city:<10} customers={count_by_city[city]:<3} spend=Rs {spend_by_city[city]:,.2f}\n")
    f.write(f"Top customer: {top_customer[0]} (Rs {top_customer[1]:,.2f})\n")

print(json.dumps(summary, indent=2))
print("Saved: output/customer_summary.json and output/customer_report.txt")
