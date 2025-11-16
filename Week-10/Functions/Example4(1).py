'''
Python Parameter Practice — Default Arguments
Part A — Multiple-choice (valid or invalid)

Determine whether the following function definitions and function calls are valid.
If invalid, provide the correct version and briefly explain the reason.

A1. Validity of function definitions
(Tests the rule: non-default parameters cannot follow default parameters)

    1 def f(a=1, b=2, c): ...

    2 def g(a, b=2, c=3): ...

    3 def h(a=1, b, c=3): ...

A2. Validity of function calls (default parameters + positional vs keyword)

Given the function:

    def connect(host, port=5432, timeout=5, ssl=False):
        return f"host={host}, port={port}, timeout={timeout}, ssl={ssl}"


Determine whether each call is valid:

A. connect("db.local")
B. connect("db.local", 5433)
C. connect("db.local", port=5434, timeout=10, ssl=True)
D. connect(host="db.local", 5432)
E. connect("db.local", 5432, timeout=10, port=6000)
F. connect("db.local", timeout=8, 5432)
G. connect("db.local", 6000, True, 3)
H. connect(host="db.local", timeout=7)
I. connect("db.local", port=5432, ssl=True)

Reminder:
    Positional arguments must be placed before keyword arguments
    A parameter cannot be assigned twice
    A default value does not change the positional order rules
'''


def connect(host, port=5432, timeout=5, ssl=False):
    return f"host={host}, port={port}, timeout={timeout}, ssl={ssl}"


connect("db.local")
connect("db.local", 5433)
connect("db.local", port=5434, timeout=10, ssl=True)
# Positional argument follows keyword argument
connect(host="db.local", port=5432)
# Parament port is already assigned
connect("db.local", 5432, timeout=10)

# Positional argument follows keyword argument
connect("db.local", timeout=8, port=5432)
connect("db.local", 6000, ssl=True, timeout=3)
connect(host="db.local", timeout=7)
connect("db.local", port=5432, ssl=True)


'''
Part B — Fill-in-the-blank (Fix the mutable default parameter pitfall)

The function below is intended to append an item to a bucket list.
If bucket is not given, it should create a new empty list.

Fill in the blanks to fix the mutable default parameter trap:
'''


def add_item(item, bucket=None):
    # If bucket is not provided, ensure a new empty list is created
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket


print(add_item("a"))         # Expected: ["a"]
print(add_item("b"))         # Expected: ["b"]  (not ["a", "b"])
print(add_item("x", ["y"]))  # Expected: ["y", "x"]
