# File: 02_list/02_case_shopping_cart.py
# Topic: Case: shopping cart -> why a LIST
# Run from anywhere:  python 02_list/02_case_shopping_cart.py

# A cart: items are added in order, the SAME item can be added twice,
# and the cart keeps changing (add / remove). That is exactly a list.
cart = ["Notebook Pack", "Pen Drive 64GB", "Notebook Pack"]
cart.append("Water Bottle")       # customer adds an item
cart.remove("Pen Drive 64GB")     # customer removes an item
print("Cart:", cart)
print("Items in cart:", len(cart))
print("Notebook Packs:", cart.count("Notebook Pack"))

# WHY NOT a set?  A set deletes duplicates -> 2 notebook packs become 1 -> wrong bill!
print("As a set:", set(cart))

# WHY NOT a tuple?  A tuple cannot change -> the customer cannot add anything.
cart_tuple = tuple(cart)
try:
    cart_tuple.append("Backpack")
except AttributeError as e:
    print("Tuple error:", e)

# WHY NOT a dict?  We have no natural key for each position; a list is simpler.
