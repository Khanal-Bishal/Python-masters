# Question 1 — Immutable argument (int)
# Predict what gets printed.

def modify_value(x):
    x = x + 10
    print("Inside function:", x)


value = 5
modify_value(value)
print("Outside function:", value)

# Question 2 — Mutable argument (list)
# Fill in the blanks so that modifying the list inside the function affects the caller.


def add_item(items):
    # items.append("new")
    items.append("new")
    print("Inside function:", items)


lst = ["old"]
add_item(lst)
print("Outside function:", lst)

# Question 3 — Mutable default parameter trap
# Fix the trap by using None and initializing inside the function.


def store(item, bucket=None):
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket


print(store("a"))     # ["a"]
print(store("b"))     # ["b"] (not ["a","b"])

# Question 4 — Immutable vs mutable mixing


def update(n, data):
    n += 1
    data.append(n)
    print("Inside:", n, data)


num = 10
arr = [10]
update(num, arr)

print("Outside:", num, arr)
