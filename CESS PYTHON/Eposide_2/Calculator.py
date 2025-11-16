first_number = int(input("Enter the first number"))
second_number = int(input("Enter the second number"))

operator = input("Enter the operator")

if operator == '+':
    print(first_number + second_number)

elif operator == '-':
    print(first_number - second_number)

elif operator == '*':
    print(first_number * second_number)

elif operator == '/':
    print(first_number / second_number)

else:
    print("Please enter a valid operator")
