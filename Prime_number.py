user_input = int(input("Enter a number"))
count = 0
for num in range(1, user_input+1):
    if user_input % num == 0:
        count += 1
    if count > 2:
        break

if (count == 2):
    print("Number is prime number")
else:
    print("Number is not a prime number")
