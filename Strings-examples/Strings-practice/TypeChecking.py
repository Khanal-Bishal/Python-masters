random_string = {
    "digit": 10,
    "alpha": "Bishal",
    "roman_number": 'IV',
    "lower_case_string": "bishal",
    "upper_case_string": "BISHAL"
}

for key, value in random_string.items():
    value = str(value)
    print(f"{value} isalnum: {value.isalnum()}")
    print(f"{value} isalpha: {value.isalpha()}")
    print(f"{value} isdecimal: {value.isdecimal()}")
    print(f"{value} isdigit: {value.isdigit()}")
    print(f"{value} isupper: {value.isupper()}")
    print(f"{value} islower: {value.islower()}")
