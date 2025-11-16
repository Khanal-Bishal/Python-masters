# Fill in each blank __ with the correct method:
# add / update / remove / discard / pop / clear

s = {1, 2}

# (1) Add a single element 42
s.add(42)

# (2) Add all elements from a list and a tuple
s.update([2, 3])
s.update((4, 5))

# (3) Remove an existing element 2; raise an error if it does not exist
s.remove(2)

# (4) Remove element 999, but do NOT raise an error if it does not exist
s.discard(999)

# (5) Pop (remove and return) a random element from the set
x = s.pop()

# (6) Clear all elements from the set
s.clear()

# Read the following code examples carefully.
# Write down the expected result or behavior
# (e.g., which elements are in the set, its length, or whether it raises an error).
# You do not need to specify the exact printed order, since sets are unordered.

# (1) add vs update (with strings)
print("---------")
s = set()
s.add("ab")
s.update("cd")
print("ab" in s, "c" in s, "d" in s, len(s))
# Question: What will be printed?
# Why is "cd" split into characters?

# (2) add vs update (with tuples/lists)
s = set()
s.add((1, 2))
s.update([(3, 4)])
print((1, 2) in s, (3, 4) in s, len(s))
# Question: Do both operations add the entire tuple as one element?

# (3) Difference between remove and discard
s = {10, 20}
try:
    s.remove(30)   # A
    print("A ok")
except KeyError:
    print("A KeyError")
s.discard(30)      # B
print("B ok")
# Question: What will be printed? Why?

# (4) pop on an empty set
s = set()
try:
    s.pop()
    print("pop ok")
except KeyError:
    print("pop KeyError")
# Question: What will happen and why?
