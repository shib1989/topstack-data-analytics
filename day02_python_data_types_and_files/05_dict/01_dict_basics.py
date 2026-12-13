# File: 05_dict/01_dict_basics.py
# Topic: dict basics - key -> value
# Run from anywhere:  python 05_dict/01_dict_basics.py

# dict = key: value pairs in { }. Look up a value by its NAME (key), not by position.
customer = {"id": "C0042", "name": "Riya Sen", "city": "Howrah", "age": 29}

print(customer["name"])                  # Riya Sen
print(customer.get("phone"))             # None -> safe when key is missing
print(customer.get("phone", "not given"))

customer["age"] = 30                     # change a value
customer["has_app"] = True               # add a new key
del customer["city"]                     # remove a key
print(customer)

print(customer.keys())
print(customer.values())
for key, value in customer.items():
    print(key, "=", value)

print("name" in customer)                # 'in' checks KEYS
