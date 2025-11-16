# Question 1: Define a lambda that returns the sum of two numbers
add =lambda first_num, second_num: first_num + second_num
print(add(3, 5))   # Expected output: 8

# Question 2: Use lambda to compute the square of a number
square = lambda num: num*num
print(square(4))   # Expected output: 16

# Question 3: Convert a string to uppercase
to_upper = lambda user_input: user_input.upper()
print(to_upper("hello"))   # Expected output: HELLO

# Question 4: Immediately call a lambda function (one-time use)
result = (lambda x: x*2)(10)
print(result)   # Expected output: 20
