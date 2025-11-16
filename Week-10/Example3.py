'''
Exercise 3: Data Classification + Container Conversion + Deduplication
Question:
Given the list:

    data = ["apple", "banana", 100, "apple", 200, 100, "pear"]

Requirements:
1 Extract all strings into a list named fruit_list
2 Extract all numbers into a set num_set (a set should remove duplicates automatically)
3 Convert fruit_list into a tuple fruit_tuple
4 Build a dictionary named result, in the following format:
{
    "fruits": (...),   # tuple
    "numbers": {...}   # set
}
'''


data = ["apple", "banana", 100, "apple", 200, 100, "pear"]

fruit_list = [d for d in data if isinstance(d, str)]
print(fruit_list)

num_set = {d for d in data if isinstance(d, int)}
print(num_set)

fruit_list = tuple(fruit_list)
random_dict = {"fruits": fruit_list, "numbers": num_set}
print(random_dict)
