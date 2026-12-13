# File: 04_set/01_set_basics.py
# Topic: set basics - unique values, no order
# Run from anywhere:  python 04_set/01_set_basics.py

# set = collection in { } with ONLY UNIQUE values and NO order.
cities = {"Kolkata", "Howrah", "Kolkata", "Bandel"}
print(cities)                 # Kolkata appears once
print(len(cities))            # 3

cities.add("Durgapur")
cities.add("Howrah")          # already there -> nothing happens
cities.discard("Bandel")
print(cities)

print("Howrah" in cities)     # very fast membership check

a = {"Kolkata", "Howrah", "Bandel"}
b = {"Howrah", "Durgapur"}
print("Union (either):", a | b)
print("Intersection (both):", a & b)
print("Difference (only in a):", a - b)

empty = set()       # NOTE: {} makes an empty DICT, not a set
print(type(empty), type({}))
