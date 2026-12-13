# File: 01_basic_types/01_int_float.py
# Topic: int and float - numbers
# Run from anywhere:  python 01_basic_types/01_int_float.py

# int = whole number (counted). float = decimal number (measured).
num_orders = 7            # you cannot place 7.5 orders -> int
price = 1499.50           # money can have paise -> float
delivery_days = 3.2       # average can be decimal -> float

print(type(num_orders))   # <class 'int'>
print(type(price))        # <class 'float'>

total = num_orders * price
print("Total bill:", total)

# Common maths
print(10 / 3)    # 3.333... normal division always gives float
print(10 // 3)   # 3  -> floor division (whole part only)
print(10 % 3)    # 1  -> remainder
print(2 ** 3)    # 8  -> power

# Careful: floats are stored approximately
print(0.1 + 0.2)              # 0.30000000000000004
print(round(0.1 + 0.2, 2))    # 0.3 -> round money values before showing them
