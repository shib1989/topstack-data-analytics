# File: 04_set/03_case_common_customers.py
# Topic: Case: customers of two stores -> why a SET
# Run from anywhere:  python 04_set/03_case_common_customers.py

chinsurah = {"C0001", "C0002", "C0005", "C0009", "C0011"}
salt_lake = {"C0002", "C0003", "C0009", "C0020"}

print("Bought from BOTH stores:", chinsurah & salt_lake)
print("Bought from ANY store:", len(chinsurah | salt_lake), "customers")
print("ONLY Chinsurah (target for Salt Lake offer):", chinsurah - salt_lake)
print("Exactly one store:", chinsurah ^ salt_lake)

# WHY a set?  These are Venn-diagram questions. Sets have them built in.
# With lists you would need a loop inside a loop:
both = []
for c in list(chinsurah):
    if c in list(salt_lake):
        both.append(c)
print("Same answer with lists (more work):", both)
