# File: 04_set/04_case_find_noisy_labels.py
# Topic: Case: finding noisy labels -> why a SET
# Run from anywhere:  python 04_set/04_case_find_noisy_labels.py

# Day 1: the City column had many spellings. A set shows every DIFFERENT spelling once.
city_column = ["Kolkata", "Howrah", "kolkata", " Howrah", "HOWRAH", "Kolkatta",
               "Salt Lake", "Salt-Lake", "Kolkata", "Bandel"]

print("Raw spellings:", set(city_column))

cleaned = [c.strip().title().replace("-", " ").replace("Kolkatta", "Kolkata")
           for c in city_column]
print("After cleaning:", set(cleaned))

# Fast checking: is this UPI ID blocked?
blocked_upi = {"fraud1@upi", "spam22@upi", "fake9@upi"}
for upi in ["riya@upi", "spam22@upi"]:
    print(upi, "blocked?", upi in blocked_upi)
# WHY a set?  'in' on a set is instant even with a million IDs; a list checks one by one.
