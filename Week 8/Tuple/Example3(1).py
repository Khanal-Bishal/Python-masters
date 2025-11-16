# Packing: assign multiple values to a single variable
data = 10, 20, 30      # pack the numbers 10, 20, 30 into one tuple
print("data =", data)

# Unpacking: assign each value in the tuple to individual variables
a, b, c = data      # unpack data into three variables
print("a =", a, ", b =", b, ", c =", c)

# Partial unpacking with *
x, *y = (1, 2, 3, 4, 5)
print("x =", x)
print("y =", y)
