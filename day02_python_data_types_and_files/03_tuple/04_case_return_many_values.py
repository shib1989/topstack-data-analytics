# File: 03_tuple/04_case_return_many_values.py
# Topic: Case: a function returning many results -> why a TUPLE
# Run from anywhere:  python 03_tuple/04_case_return_many_values.py

# A function can only return ONE thing. To return min, max and average together,
# Python packs them into a tuple.
def summary(values):
    return min(values), max(values), round(sum(values) / len(values), 2)

spend = [8200, 4300, 15900, 6100, 11200]
result = summary(spend)
print(result, type(result))

low, high, avg = summary(spend)    # unpack into names
print("Lowest:", low, "Highest:", high, "Average:", avg)

# WHY a tuple?  The three results are a fixed package; nobody should append a 4th.
