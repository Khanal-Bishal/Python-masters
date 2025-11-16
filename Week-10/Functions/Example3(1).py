'''
Part A — Multiple-choice (valid or invalid keyword usage)

Given the function:


def create_label(text, width, align='left', border=False):
    """Return a string label with settings."""
    return f"text={text!r}, width={width}, align={align}, border={border}"

Determine whether each function call is valid (runs without error) or invalid (causes an error).
If invalid, write a correct version and briefly explain the reason.

A. create_label('Hi', 20, align='center', border=True)
B. create_label(text='Hi', width=20, border=True, align='right')
C. create_label(width=20, 'Hi')
D. create_label('Hi', 20, width=30)
E. create_label('Hi', width=20, align='center', border=True)
F. create_label('Hi', align='center', 20)
G. create_label('Hi', 20, 'right')
H. create_label(text='Hi', 20)
I. create_label('Hi', width=20, align='center')
'''


def create_label(text, width, align='left', border=False):
    """Return a string label with settings."""
    return f"text={text!r}, width={width}, align={align}, border={border}"


print(create_label('Hi', 20, align='center', border=True))
print(create_label(text='Hi', width=20, border=True, align='right'))
# Positional parameter cannot be followed by keyword parameter
print(create_label(width=20, text="Hi"))

# Width is already passes
print(create_label('Hi', 20, "center"))

print(create_label('Hi', width=20, align='center', border=True))
print(create_label('Hi', 20, align='center'))
print(create_label('Hi', 20, 'right'))

# Positional arugment cannot appear after keyword argument
print(create_label('Hi', 20))

print(create_label('Hi', width=20, align='center'))

'''
Part B — Fill-in-the-blank
Question 1 — Use keyword arguments clearly
'''


def calc_price(price, tax, discount):
    return price + tax - discount


# Use keyword arguments to make the meaning clear
final_price = calc_price(price=100, tax=15, discount=5)
print(final_price)

# All three arguments must be keyword arguments.

# Question 2 — Observe how keyword parameters override default values


def power(base, exponent=2):
    return base ** exponent


result1 = power(5)      # use default exponent
result2 = power(5, 5)   # override exponent using a keyword argument

print(result1, result2)

# Hint: result1 should compute 5² = 25.
