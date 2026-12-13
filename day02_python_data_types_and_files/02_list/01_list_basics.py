# File: 02_list/01_list_basics.py
# Topic: list basics - ordered, changeable, allows duplicates
# Run from anywhere:  python 02_list/01_list_basics.py

# list = ordered collection in [ ]. Can change. Can repeat values.
cities = ["Kolkata", "Howrah", "Bandel"]

print(cities[0])        # Kolkata   (first)
print(cities[-1])       # Bandel    (last)
print(cities[0:2])      # ['Kolkata', 'Howrah']  (slice)

cities.append("Durgapur")       # add at the end
cities.insert(1, "Chinsurah")   # add at position 1
cities.remove("Howrah")         # remove by value
print(cities, len(cities))

ages = [25, 31, 42, 31, 19]
print("Sum:", sum(ages), "Max:", max(ages), "Min:", min(ages))
print("Average:", sum(ages) / len(ages))
print("Sorted:", sorted(ages))
print("How many 31s:", ages.count(31))

# Loop over a list
for c in cities:
    print("Store in", c)
