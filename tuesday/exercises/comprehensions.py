
#old

squares = []

for number in range(1, 6):
    squares.append(number ** 2)

print(squares)


#comprehension

squares = [number ** 2 for number in range(1, 6)]
# squares = {number: number ** 2 for number in range(1, 6)}

print(squares)


numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even_numbers = [number for number in numbers if number % 2 == 0]

print(even_numbers)



sqqquares = [number ** 2 for number in range(1,11)]
print(sqqquares)

names = ["Aaditya", "John", "Doe", "Jane", "Smith"]
for name in names:
    print(name.upper())

uppercase_names = [name.upper() for name in names]

print(uppercase_names)


num = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

odd_num = [number for number in num if number%2 != 0]
print(odd_num)

cube_dict = {number:number ** 3 for number in range (1,6)}

print(cube_dict)