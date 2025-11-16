# users_details = {"name": 'bishal', 'age': 34, 'address': 'nanjing'}

# for key, value in users_details.items():
#     print(f"{key} : {value}")

users_details = [
    {"name": 'bishal', 'age': 34, 'address': 'nanjing'},
    {"name": 'rasik', 'age': 44, 'address': 'budhanilakhanta'},
    {"name": 'umace', 'age': 34, 'address': 'sukedhara'},
]

for user in users_details:
    name, age, address = user.values()
    print(f"{name} is {age} years old and lives in {address}")
