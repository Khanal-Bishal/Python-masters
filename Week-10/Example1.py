'''
Exercise 1: Creating and Accessing Data Containers
Question:
Create the following five kinds of Python data containers and access specific elements:

1 Create a string s with the content "Python_Programming"

2 Create a list lst using two different methods:
    Method 1: using []
    Method 2: using list() to convert string s into a list
3 Use tuple() to convert list [10, 20, 30, 40] into a tuple tup

4 Use {} to create a set st with the content {3, 3, 2, 1, 2, 1}

5 Use dict() to create a dictionary d with the following key-value pairs:
    name="Alice", age=20, score=90

Access requirements:
    Print the 7th character of string s
    Print the first element of list lst
    Print the second-to-last element of tuple tup
    Check whether the number 2 exists in the set st
        Hint: a set does not support subscript indexing
    Access the value of "score" in dictionary d
        Access once using d["score"], and once using d.get("score")
'''
# Question 1
s = "Python Programming"
first_random_list = []
second_random_list = list(s)
st = {3, 3, 2, 1, 2, 1}
random_dict = {"name": "Alice", "age": 20, "score": 90}

lst = [10, 20, 30, 40]
tup = tuple(lst)

print(s[6])
print(lst[0])
print(tup[2:])

if (2 in st):
    print("The number exists in the set")
else:
    print("The number does not exists in the set")
print(random_dict["score"])
print(random_dict.get("score"))
