# Question 1 — Returning a value
def add(a, b):
    return a+b


result = add(3, 4)
print(result)   # Expected: 7

# Question 2 — What is returned when a function has no return statement?


def greet(name):
    print("Hello", name)


r = greet("Alice")  # This will return None, so the value of r = None
print(r)   # Expected: None

# Question 3 — Nested function returns the result of inner function


def outer_3():
    def inner():
        return "OK"
    return inner()


print(outer_3())   # Expected: "OK"

# Question 4 — Nested function accessing outer variable


def outer_4(x):
    def inner():
        return x * 2
    return inner()


print(outer_4(5))   # Expected: 10

# Question 5 — Returning a function (return inner itself, not the result)


def outer_5():
    def inner():
        return "Hi"
    return inner()


f = outer_5()
print(f)   # Expected: "Hi"
# or
f = outer_5
print(f())

# Question 6 — Calling the inner function immediately


def outer_6():
    def inner():
        return 100
    return inner() + 50


print(outer_6())   # Expected: 150

# Question 7 — Only the first return executes


def test():
    return 1
    # This code never runs
    print("This code will never run because it is below the return statement")


print(test())   # Expected: 1

# Question 8 — Returning multiple values


def calc(x, y):
    return x+y, x*y


a, b = calc(3, 4)
print(a, b)    # Expected: 7  12
