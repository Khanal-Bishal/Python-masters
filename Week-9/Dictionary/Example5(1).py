# (1) Define a dictionary of product prices
prices = {
    "apple": 3.5,
    "banana": 2.0,
    "cherry": 10.0
}

# (2) Get all keys
all_keys = prices.keys()
print(sorted(list(all_keys)), "== ['apple', 'banana', 'cherry']")

# (3) Get all values
all_values = prices.values()
print(sorted(list(all_values)), "== [2.0, 3.5, 10.0]")

# (4) Get all items (key-value pairs)
all_items = prices.items()
# all_items should be something like: dict_items([('apple', 3.5), ('banana', 2.0), ('cherry', 10.0)])
print(type(all_items).__name__, "== dict_items")

# (5) Loop (iterate) through all key-value pairs in the dictionary
for k, v in prices.items():
    print(k, "->", v)
# Question 5-1: What is k? __
# Question 5-2: What is v? __

# (6) Check membership using `in` on the dictionary
print("apple" in prices, "== True")
print("orange" in prices, "== False")
# Question 6-1: In membership test `x in prices`, are we checking keys or values? __

# (7) Check if a value exists in the dictionary (not a key!)
print(10.0 in prices.values(), "== True")   # Is 10.0 one of the values?
print(5.0 in prices.values(), "== False")  # Is 5.0 one of the values?
# Question 7-1: Why can't we just write `10.0 in prices` here? __

# (8) Build a list of strings "name:price" while looping
pairs = []
for key in prices.keys():
    pairs.append(f"{key}:{prices[key]}")
print(sorted(pairs))
# Expected result (order may vary):
# ['apple:3.5', 'banana:2.0', 'cherry:10.0']
