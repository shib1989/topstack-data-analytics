# File: 01_basic_types/03_bool_none.py
# Topic: bool and None - yes/no and missing
# Run from anywhere:  python 01_basic_types/03_bool_none.py

# bool = only True or False
has_app = True
is_premium = False
print(type(has_app))                   # <class 'bool'>

# Comparisons always give a bool
age = 34
print(age > 18)                        # True
print(age >= 18 and has_app)           # True -> both must be True
print(is_premium or has_app)           # True -> any one True is enough

# None = "no value here" (missing data)
income = None
print(income is None)                  # True -> use 'is None' to check missing

# Real use: skip missing values before maths
incomes = [45000, None, 32000, None, 51000]
known = [x for x in incomes if x is not None]
print("Known incomes:", known)
print("Average of known:", sum(known) / len(known))
