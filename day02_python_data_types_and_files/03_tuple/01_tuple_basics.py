# File: 03_tuple/01_tuple_basics.py
# Topic: tuple basics - ordered, cannot change
# Run from anywhere:  python 03_tuple/01_tuple_basics.py

# tuple = ordered collection in ( ). Once made, it CANNOT be changed (immutable).
membership_tiers = ("Silver", "Gold", "Platinum")
print(membership_tiers[1])          # Gold
print(len(membership_tiers))        # 3
print("Gold" in membership_tiers)   # True

# Unpacking: give each value a name in one line
location = (22.90, 88.39)
lat, lon = location
print("Latitude:", lat, "Longitude:", lon)

# Trying to change it fails -> this protection is the whole point
try:
    membership_tiers[0] = "Bronze"
except TypeError as e:
    print("Error:", e)

# One-item tuple needs a comma
single = ("Gold",)
print(type(single), type(("Gold")))   # tuple vs str
