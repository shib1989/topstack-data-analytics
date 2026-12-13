# File: 04_set/02_case_unique_visitors.py
# Topic: Case: unique website visitors -> why a SET
# Run from anywhere:  python 04_set/02_case_unique_visitors.py

# The website log records a user ID every time a page is opened.
visits = ["C0012", "C0040", "C0012", "C0007", "C0040", "C0012", "C0099"]

print("Page views (list length):", len(visits))
print("Unique visitors (set length):", len(set(visits)))

# A daily report needs UNIQUE people, not clicks.
# WHY NOT a list?  The same person is counted again and again.
# WHY NOT a tuple?  Same problem - duplicates stay.
# A set removes repeats automatically, in one step.
