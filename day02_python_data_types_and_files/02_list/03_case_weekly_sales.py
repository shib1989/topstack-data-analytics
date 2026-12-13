# File: 02_list/03_case_weekly_sales.py
# Topic: Case: daily sales of a week -> why a LIST
# Run from anywhere:  python 02_list/03_case_weekly_sales.py

# Sales for Mon..Sun. ORDER matters (day 1, day 2...). Two days can have the SAME value.
days  = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
sales = [12000, 15500, 12000, 18200, 21000, 30500, 27800]

print("Week total:", sum(sales))
print("Daily average:", round(sum(sales) / len(sales), 2))

best = max(sales)
best_day = days[sales.index(best)]      # position links the two lists
print("Best day:", best_day, best)

weekend = sales[5:]                     # slicing works because of order
print("Weekend sales:", weekend, "=", sum(weekend))

# Growth from one day to the next needs order:
for i in range(1, len(sales)):
    print(days[i], "change:", sales[i] - sales[i - 1])

# WHY NOT a set?  Mon and Wed both = 12000 -> one would vanish, and order is lost.
print("As a set:", set(sales))
