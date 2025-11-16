# Set Relations and Membership Tests

A = {1, 2, 3, 4}
B = {2, 3}
C = {3, 4, 5}
x = 3
y = 6

# (1) Check whether an element is in a set
print(x in A, "== True")
print(y in A, "== False")

# (2) Check whether two sets are completely equal
print(A == {1, 2, 3, 4}, "== True")
print(A == C, "== False")

# (3) Check whether two sets are not equal
print(A != B, "== True")

# (4) Check subset and superset relations
print(B <= A, "== True")   # Is B a subset of A?
print(A >= B, "== True")   # Is A a superset of B?
print(C <= A, "== False")  # C is not a subset of A
