# Use set operators to implement:
# union |, intersection&, difference -,
# symmetric difference set ^ (union intersection)

A = {1, 2, 3, 4}
B = {3, 4, 5}
C = [1, 1, 2, 3]
D = (2, 2, 3, 4)

print(A | B, "== {1, 2, 3, 4, 5}")
print(A & B, "== {3, 4}")
print(A - B, "== {1, 2}")
print(B - A, "== {5}")
print(A ^ B, "== {1, 2, 5}")
print(set(C) | set(D), "== {1, 2, 3, 4}")
print(set(C) & set(D), "== {2, 3}")
print(set(C) ^ set(D), "== {1, 4}")
print(set(D) - set(C), "== {4}")
print({1, 2, 3} - {2}, "== {1, 3}")
print({1, 2} | {3, 4}, "== {1, 2, 3, 4}")
print({1, 2} & {3, 4}, "== set()")
