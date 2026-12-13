# File: 05_dict/04_case_count_frequency.py
# Topic: Case: counting how often each value appears -> why a DICT
# Run from anywhere:  python 05_dict/04_case_count_frequency.py

# How many customers per city? (This is what pandas value_counts() does.)
cities = ["Kolkata", "Howrah", "Kolkata", "Bandel", "Salt Lake", "Kolkata", "Howrah"]

counts = {}
for c in cities:
    counts[c] = counts.get(c, 0) + 1     # start at 0 if the city is new
print(counts)

top_city = max(counts, key=counts.get)
print("Most customers in:", top_city, counts[top_city])

# Python's shortcut does the same thing:
from collections import Counter
print(Counter(cities))

# WHY a dict?  Each label (key) needs its own running count (value).
# A set would only tell WHICH cities exist, not HOW MANY.
