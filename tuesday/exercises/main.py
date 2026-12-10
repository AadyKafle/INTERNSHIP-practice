from calculator import add, divide

try:
    num = int(input('Enter a number'))
    num2 = int (input('Enter another number'))
    print(add(num,num2))
    print(divide(num,num2))

except ZeroDivisionError as error:
    print(error)

except ValueError as error:
    print("Invalid input:", error)

import calculator as c
print(c.add(10, 5))
print(c.subtract(10, 5))
print(c.multiply(10, 5))
print(c.divide(10, 5))


import math
import random

print(math.sqrt(25))  # 5.0
print(math.factorial(5))  # 120
print(random.randint(1, 10))

import datetime
today = datetime.date.today()
print(today)