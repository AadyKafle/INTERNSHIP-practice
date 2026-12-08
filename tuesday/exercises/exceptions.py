#general exception handling

try:
    number = int(input("Enter a number: "))
    result = 100 / number

except Exception as error:
    print("Something went wrong:", error)





try:
    with open("missing.txt", "r") as file:
        print(file.read())

except FileNotFoundError:
    print("The file does not exist!")






try:
    number = int(input("Enter a number: "))
    result = 100 / number
    print(result)

except ValueError:
    print("Please enter a valid integer.")

except ZeroDivisionError:
    print("You cannot divide by zero.")





try:
    number = int(input("Enter a number: "))
    print(number)

except ValueError:
    print("Invalid input.")

else:
    print(f'500 / {number} =', 500 / number)

finally:
    print("Program execution completed.")