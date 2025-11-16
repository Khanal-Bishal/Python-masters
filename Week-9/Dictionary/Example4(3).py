# (1) Define a simple nested dictionary of students
students = {
    "Alice": {"math": 90, "physics": 85},
    "Bob": {"math": 75, "physics": 92}
}

# (2) Add a new student directly by key assignment

students["Charlie"] = {"math": 88, "physics": 91}
print("Charlie" in students, "== True")

# (3) Add a new key using setdefault()
students.setdefault("David", {})
print(students["David"], "== {}")

# (4) Update a student’s score directly by assignment
students["Alice"]["math"] = 95
print(students["Alice"]["math"], "== 95")

# (5) Update multiple students at once using update()
students.update({
    "Eve": {"math": 88, "physics": 91},
    "Frank": {"math": 72, "physics": 80}
})
print("Eve" in students and "Frank" in students, "== True")

# (6) Remove a specific key-value pair using del
del students["Frank"]
print("Frank" in students, "== false")

# (7) Remove a specific key-value pair using pop()
removed = students.pop("Eve")
print("Eve" in students, "== false")
print("Removed:", removed)

# (8) Use popitem() to remove the last inserted key-value pair
last_pair = students.popitem()
print(type(last_pair) == tuple, "== True")

# (9) Compare pop() and popitem():
# Q9-1: pop() removes a key you specify. popitem() removes the __ one.
# Q9-2: What type does popitem() return? __

# (10) Clear the inner dictionary for one student
students["Bob"].clear()
print(students["Bob"], "== {}")

# (11) Clear the entire dictionary
students.clear()
print(students, "== {}")

# (12) Compare clear() and del:
# Q12-1: clear() deletes __
# Q12-2: del students deletes __
