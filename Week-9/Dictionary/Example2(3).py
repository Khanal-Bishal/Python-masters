# (1) Define a simple dictionary of students and their scores
scores = {"Alice": 90, "Bob": 85}

# (2) Access an existing key using get()
print(scores.get("Alice"), "== 90")

# (3) Access a non-existent key using get() with a default value
print(scores.get("Charlie", 0), "== 0")

# (4) Access a non-existent key using setdefault()
print(scores.setdefault("David", 70), "== 70")

# (5) Check the dictionary content after setdefault()
print("David" in scores, "== True")
print(scores["David"], "== 70")

# (6) Compare with get(): Does get() actually add a new key?
print("Charlie" in scores, "== false")   # Should this be True or False?

# (7) Using setdefault() again on an existing key
print(scores.setdefault("Bob", 100), "== 85")   # What value is returned?

# (8) Final dictionary
print(scores)
# Question 8-1: Does setdefault() modify the dictionary if the key already exists?  __
# Question 8-2: Which method (get / setdefault) changes the dictionary?  __
