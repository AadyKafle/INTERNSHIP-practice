dictn = {
    'names': ["Aaditya", "John", "Doe"],
    'ages': [23, 30, 25],
    'roles': ["Developer", "Manager", "Designer"]

}

print(dictn.values())

for key in dictn:
    print(key)

for values in dictn.values():
    print(values)

for key, value in dictn.items():
    print(key, value)

dictn.update({'salary': [50000, 60000, 55000]})

print(dictn)

print(dictn.get('skills', 'Not specified'))

employees = [
    {
        "name": "Aaditya",
        "age": 23,
        "role": "Developer"
    },
    {
        "name": "John",
        "age": 30,
        "role": "Manager"
    },
    {
        "name": "Doe",
        "age": 25,
        "role": "Designer"
    }
]

for employee in employees:
    print(employee["name"], employee["role"])