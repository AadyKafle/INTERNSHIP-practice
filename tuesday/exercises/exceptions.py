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

except ZeroDivisionError:
    print("Cannot divide by zero.")

else:
    print(f' {number}/100 =', number/100)

finally:
    print("Program execution completed.")