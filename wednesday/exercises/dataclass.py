# class Employee:
#     def __init__(self, name: str, age: int, department: str):
#         self.name = name
#         self.age = age
#         self.department = department



from dataclasses import dataclass
from typing import TypedDict,  NotRequired


@dataclass
class Employee:
    name: str
    age: int
    department: str


employee1 = Employee("Aaditya", 23, "Engineering")

print(employee1.name)
print(employee1.age)
print(employee1.department)


class EmployeeDict(TypedDict):
    name: str
    age: int
    department: NotRequired[str]


employee: EmployeeDict = {
    "name": "Aaditya",
    "age": 23
}