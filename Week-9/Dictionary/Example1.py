# (1) Define an empty dictionary using {}
d1 = __
print(type(d1) == dict, "== True")

# (2) Define a dictionary storing students’ scores (keys: names, values: scores)
scores = __
print(scores["Alice"] == 95, "== True")

# (3) Use dict(...) syntax to define a dictionary (keys must be valid identifiers)
info = __
print(info["age"] == 20 and info["city"] == "Tokyo", "== True")

# (4) Is the following dictionary definition valid?
d2 = {"x": 1, "y": 2, "x": 3}
# Q4-1: What is d2["x"]?   __
# Q4-2: Does it raise an error?   __

# (5) Are the following keys valid?
good_keys = {
    1: "number",
    "name": "Alice",
    (1, 2): "a tuple key"
}
print("name" in good_keys, "== True")
# Q5-1: Why can (1, 2) be a key?         __
# Q5-2: Can [1, 2] be a key? Why?       __

