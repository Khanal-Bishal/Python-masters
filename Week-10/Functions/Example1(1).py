'''
Task:

1 Define a function named show_message(name) that takes one parameter name and prints:
Hello, <name>!

2 Call this function in two different places:
    (a) Call the function once at the top level (right after the function definition), passing "Alice" as the argument.
    (b) Use a for loop to call the function multiple times, passing the names "Carol" and "Dave".

3 Thinking question (do not run, just answer in a comment):
    What will happen if you call show_message("Zoe") before the function definition at the top level?
'''

# show_message("zoe")
# Calling the function before its definition raises a NameError


def show_message(name):
    print(f"Hello, {name}")


show_message("Alice")

for name in ["Carol", "Dave"]:
    show_message(name)
