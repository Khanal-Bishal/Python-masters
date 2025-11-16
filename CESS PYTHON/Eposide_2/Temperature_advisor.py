temperature = int(input("Enter the temperature"))

if temperature < 10:
    print("The temperature os too cold")
elif 10 <= temperature <= 30:
    print("The temperature is pleasant")
else:
    print("The temperature is too hot")
