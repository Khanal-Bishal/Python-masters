# 1) Define & Access
t = (3, 1, 4, 1, 5)
print("t =", t, "| id(t) =", id(t))
print("First element t[0] =", t[0])
print("Last element t[-1] =", t[-1])
print("Slice 1:4 =", t[1:4])

# 2) Concatenate (creates a NEW tuple) — show with id()
t2 = (9, 2)
merged = t + t2
print("Original t stays unchanged:", t, "| id(t) =", id(t))
print("t2 =", t2, "| id(t2) =", id(t2))
print("Concatenated NEW tuple merged =", merged, "| id(merged) =", id(merged))
print(id(t) is id(t2))  # id(t) is id(t2)?

# 3) len / max / min
print("len(t) =", len(t))
print("max(t) =", max(t))
print("min(t) =", min(t))

# 4) count / index
print("t.count(1) =", t.count(1))   # how many times 1 appears
print("t.index(4) =", t.index(4))   # first index where 4 appears

# 5) del: you cannot delete a single element from a tuple, but you can delete the entire variable
# del t[0]  # is it right?

print("We cannot delete a single element from a tuple so t[0] is invalid")

# Deleting the entire tuple variable works
t_tmp = (7, 8)
print("t_tmp before deleting:", t_tmp, "| id(t_tmp) =", id(t_tmp))
del t_tmp
print("Name error")  # is it right?
