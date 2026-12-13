# File: 01_basic_types/02_strings.py
# Topic: str - text
# Run from anywhere:  python 01_basic_types/02_strings.py

# str = text inside quotes. Names, cities, IDs, reviews.
city = "  kolkata "
customer_id = "C0042"
pin_code = "712101"      # digits, but we never do maths on a PIN -> keep it as str

print(len(customer_id))          # 5 characters
print(customer_id[0])            # 'C'  -> first character (index starts at 0)
print(customer_id[1:])           # '0042' -> slicing

# Cleaning text (remember the noisy cities from Day 1!)
clean_city = city.strip().title()    # remove spaces, then Capital First Letter
print("[" + city + "] ->", "[" + clean_city + "]")

print("HOWRAH".lower())              # howrah
print("Salt-Lake".replace("-", " ")) # Salt Lake

# f-string: easy way to mix text and values
name, spend = "Riya Sen", 12500.75
print(f"{name} spent Rs {spend}")

# Strings cannot be changed in place (immutable)
review = "good product"
print(review.upper())   # gives a NEW string
print(review)           # original is unchanged
