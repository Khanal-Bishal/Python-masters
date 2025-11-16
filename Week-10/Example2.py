'''
Exercise 2: Data Operations (Add / Delete / Modify / Query)
Question:
Write the result of the following code and explain the behavior (especially mutability and duplicated elements):

    s = "hello"
    lst = [1, 2, 3]
    tup = (10, 20, 30)
    st = {1, 2, 2, 3}
    d = {"a": 100, "b": 200}

Perform the following operations:
1 Concatenate " world" to string s

2 Append 4 to the end of list lst, then insert 0 at the beginning
3 Try to append 40 to tuple tup
    Explain whether modification is allowed and why
4 Add elements 2 and 4 to set st
    Does a set allow duplicate elements?
5Modify the value of key "b" in dictionary d to 999, then delete key "a"
'''


s = "hello"
lst = [1, 2, 3]
tup = (10, 20, 30)
st = {1, 2, 2, 3}
d = {"a": 100, "b": 200}

s = s + "world"

lst.append(4)
lst.insert(0, 0)

# We cannot append 40 to tuple because the tuple is immutable
# adding 40 to the existing tuple would create a new tuple with (old tuple, 40)

st.update([2, 4])
print(st)
# No set does not allow duplicate elements

d["b"] = 999
del d["a"]
print(d)
