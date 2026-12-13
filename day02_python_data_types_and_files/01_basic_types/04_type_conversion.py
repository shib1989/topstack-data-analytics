# File: 01_basic_types/04_type_conversion.py
# Topic: type conversion - fixing types
# Run from anywhere:  python 01_basic_types/04_type_conversion.py

# Data from files and input() always comes as TEXT (str). We must convert it.
age_text = "34"
print(age_text + "1")        # '341'  -> joins text, not maths!
print(int(age_text) + 1)     # 35     -> convert first

print(float("3.2"))          # 3.2
print(str(712101))           # '712101'

# The Day 1 problem: "45,000" stored as text
income_text = "45,000"
income = int(income_text.replace(",", ""))
print(income, type(income))

# Converting something that is not a number gives an error -> handle it
for value in ["52000", "NA", "?", "48,500"]:
    try:
        print(value, "->", int(value.replace(",", "")))
    except ValueError:
        print(value, "-> not a number, treat as missing (None)")

# bool() trap: any non-empty text is True
print(bool("False"))   # True  (!) because the text is not empty
print(bool(""))        # False
