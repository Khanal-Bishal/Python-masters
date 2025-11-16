# Generator expression: compute the squares of even numbers from 1 to 10
gen = (n * n for n in range(1, 11) if n % 2 == 0)
# It's only a generator object, nothing is computed yet
print("gen =", gen)

# Use next() to get values one by one (lazy evaluation)
print(next(gen))  # 2^2 = 4
print(gen.__next__())  # 4^2 = 16

# Iterate over the remaining values
for v in gen:
    print("from loop:", v)

# Once consumed, the generator becomes exhausted (no elements left)
print(list(gen))  # [] because the generator is already exhausted
