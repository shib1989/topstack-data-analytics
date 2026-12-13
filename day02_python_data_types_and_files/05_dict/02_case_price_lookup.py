# File: 05_dict/02_case_price_lookup.py
# Topic: Case: product price lookup -> why a DICT
# Run from anywhere:  python 05_dict/02_case_price_lookup.py

# At billing we know the product NAME and need its PRICE instantly.
prices = {"Laptop Bag": 1499, "Wireless Mouse": 599, "Notebook Pack": 249,
          "Water Bottle": 399, "Earphones": 899}

cart = ["Notebook Pack", "Earphones", "Notebook Pack"]     # a list (from 02_list)
bill = 0
for item in cart:
    bill += prices[item]          # direct lookup by name
print("Bill:", bill)

# WHY NOT a list of pairs?  We would have to search every time:
price_list = [("Laptop Bag", 1499), ("Wireless Mouse", 599), ("Notebook Pack", 249)]
for name, p in price_list:        # loop until found -> slow for 10,000 products
    if name == "Notebook Pack":
        print("Found by searching:", p)

# Price change = update one key
prices["Earphones"] = 849
print("New earphone price:", prices["Earphones"])
