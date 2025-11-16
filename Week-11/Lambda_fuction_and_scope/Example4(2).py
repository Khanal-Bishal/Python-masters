# Question 1 — Local variable inside a function
x = 10


def demo():
    x = 5
    print("Inside:", x)


demo()
print("Outside:", x)   # Expected output: Inside: 5 , Outside: 10

# Question 2 — Function cannot access local variable outside


def test():
    a = 3
    return a


print(test())
# print(a)   # Should cause an error if executed

# Question 3 — global keyword modifies global variable
count = 0


def add():
    global count
    count = count + 1


add()
print(count)   # Expected output: 1

# Question 4 — internal variable overrides outer variable (without global)
x = 10


def change():
    x = 20
    print(x)


change()
print(x)   # Expected output: 20 inside, 10 outside

# Question 5 — nested function reads outer variable (no modification)


def outer_1():
    msg = "hello"

    def inner():
        print(msg)
    inner()


outer_1()   # Expected output: hello

# Question 6 — modify enclosing variable using nonlocal


def outer_2():
    num = 1

    def inner():
        nonlocal num
        num = num + 1
    inner()
    print(num)


outer_2()   # Expected output: 2

# Question 7 — priority: local > global
value = 100


def show():
    value = 50
    print(value)


show()        # Expected: 50
print(value)  # Expected: 100

# Question 8 — function returns value, not the local name


def compute():
    result = 42
    return result


x = compute()
print(x)   # Expected output: 42
