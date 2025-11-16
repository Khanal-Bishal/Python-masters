# (1) Define a nested dictionary of students with subject scores
students = {
    "Alice": {"math": 90, "physics": 85},
    "Bob": {"math": 75, "physics": 92}
}

# (2) Use get() to safely access a nested value
print(students.get("Alice", {}).get("math"), "== 90")

# (3) Use get() to access a missing student with a default value
print(students.get("Charlie", {}), "== {}")

# (4) Use setdefault() to ensure a student exists, with default empty dictionary
students.setdefault("David", {})
print("David" in students, "== True")

# (5) Now set a default subject score for David (if not already present)
students["David"].setdefault("math", 60)
print(students["David"]["math"], "== 60")

# (6) Compare with get(): does get() actually add a new key?
print("Charlie" in students, "== false")  # Should this be True or False?

# (7) Use setdefault() again on an existing student
students.setdefault("Alice", {"math": 0})
# What happens to Alice’s math score?
print(students["Alice"]["math"], "== 90")

# (8) Print final dictionary
print(students)
# Q8-1: Does get() ever modify the dictionary?  __
# Q8-2: Which method (get / setdefault) changes the dictionary?  __
