# __init__() is a special method that runs automatically when you create an object.
# self refers to the particular object being created.
# self.name, self.age, and self.course are attributes belonging to that object.
# student1 and student2 are separate objects created from the same class.


# class Student:
#     def __init__(self, name, age, course):
#         self.name = name
#         self.age = age
#         self.course = course

#student1 = Student("Aaditya", 23, "Python") -> Student.__init__(student1, "Aaditya", 23, "Python")
#self.(anyname) = name   self.student_name = name also works

#When a function belongs to a class, we call it a method.



class BankAccount:

    def __init__(self, owner : str="Anonymous", balance: float =0) -> None:
        self.owner = owner
        self.balance = balance

    def deposit(self, amount : float) -> None:
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")

        self.balance += amount
        print(f"Deposited {amount}. New balance: {self.balance}")

    def withdraw(self, amount : float) -> None:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")

        if amount > self.balance:
            raise ValueError("Insufficient balance.")

        self.balance -= amount
        print(f"Withdrawn {amount}. New balance: {self.balance}")

    def show_balance(self) -> None:
        print(f"{self.owner}'s account balance: {self.balance}")




account1 = BankAccount("Aady",3000)

account1.show_balance()
account2 = BankAccount("John", 1200)


x = int(input("Enter the amount to deposit: "))
account1.deposit(x)
account1.show_balance()


account2.withdraw(200)

account2.show_balance()