employee = ("Aaditya", 23, "Developer")

print(employee[0])  # Output: Aaditya
print(employee[1])  # Output: 23
print(employee[2])  # Output: Developer

name,age,role = employee
print(name)  # Output: Aaditya
print(age)   # Output: 23
print(role)  # Output: Developer

len(employee)  # Output: 3

numbers = (10, 20, 30, 20, 40, 20)
print('number of times 20 have appeared:',numbers.count(20))