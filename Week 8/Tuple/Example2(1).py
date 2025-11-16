# Initial: A tuple that contains a mutable list
t = (1, 2, [10, 20], 3)
print("INIT  t      =", t,        "| id(t)      =", id(t))
print("INIT  t[2]   =", t[2],     "| id(t[2])   =", id(t[2]))
print("-" * 60)

# ① Modify an element inside the list (in-place change; list id remains the same)
t[2][0] = 99
print("STEP1 t      =", t,        "| id(t)      =", id(t))
print("STEP1 t[2]   =", t[2],     "| id(t[2])   =", id(t[2]))
print("-" * 60)

# ② Replace the entire contents of the list (still in-place, id stays the same)
# equivalent to: t[2].clear(); t[2].extend(['a', 'b', 'c'])
t[2][:] = ['a', 'b', 'c']
print("STEP2 t      =", t,        "| id(t)      =", id(t))
# "<- same id (in-place full-content replace)"
print("STEP2 t[2]   =", t[2],     "| id(t[2])   =", id(t[2]))
print("-" * 60)

# ③ You cannot reassign a new list to t[2] directly (tuples are immutable)
try:
    t[2] = [7, 8]  # is it right?
except Exception as e:
    print(e)

print("-" * 60)

# ④ To replace the entire list, you must create a new tuple
t = (t[0], t[1], [7, 8], t[3])  # create a new tuple with a new list
print("STEP4 NEW t  =", t,        "| id(t)      =", id(t),   "<- new tuple")
print("STEP4 NEW t[2] =", t[2],   "| id(t[2])   =",
      id(t[2]), "<- new list object with new id")
