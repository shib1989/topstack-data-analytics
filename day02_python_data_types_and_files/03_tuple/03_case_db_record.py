# File: 03_tuple/03_case_db_record.py
# Topic: Case: rows from a database -> why a TUPLE
# Run from anywhere:  python 03_tuple/03_case_db_record.py

# When you read rows from a SQL database in Python, each row comes back as a TUPLE.
# A row is a fixed record: (id, name, city). It should not be edited by accident.
import sqlite3   # small database built into Python

con = sqlite3.connect(":memory:")       # a temporary database in memory
con.execute("CREATE TABLE customers (id TEXT, name TEXT, city TEXT)")
con.executemany("INSERT INTO customers VALUES (?, ?, ?)",
                [("C0001", "Moumita Khan", "Howrah"),
                 ("C0002", "Sourav Kar", "Salt Lake"),
                 ("C0003", "Arjun Das", "Kolkata")])

rows = con.execute("SELECT id, name, city FROM customers").fetchall()
print(rows)                 # a list of tuples
print(type(rows[0]))        # <class 'tuple'>

for cid, name, city in rows:       # unpack each record
    print(cid, "|", name, "|", city)

# WHY a tuple?  Fixed number of fields, fixed order, read-only record.
# We will use this again in the SQL module.
