# File: 02_list/04_case_token_queue.py
# Topic: Case: token queue at a service counter -> why a LIST
# Run from anywhere:  python 02_list/04_case_token_queue.py

# First come, first served. New tokens join at the END, served from the FRONT.
queue = []
for token in ["T101", "T102", "T103"]:
    queue.append(token)              # people arrive
print("Waiting:", queue)

served = queue.pop(0)                # serve the first person
print("Now serving:", served)
queue.append("T104")                 # a new person arrives
print("Waiting:", queue)

# WHY a list?  We need ORDER (who came first) and we need to CHANGE it all the time.
# Tuple: cannot change.  Set: has no order, so "who is first?" has no answer.
# (For very long queues Python has collections.deque - same idea, faster.)
