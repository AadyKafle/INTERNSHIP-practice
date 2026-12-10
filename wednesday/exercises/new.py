from typing import Union, Optional



# def display(value: Union[int, str]) -> None:
#     print(value)


def area(length: int , width: int) -> int:
    return length * width

print(area(5, 10))  # Output: 50


def display_user_id (user_id: int | str) -> str:
    return f"User ID: {user_id}"
print(display_user_id(123))  # Output: User ID: 123



# orrr def greet_user(name: str | None = None) -> str:
def greet_user(name: Optional[str] = None) -> str:
    if name is None:
        return "Hello, Guest!"
    else:
        return f"Hello, {name}!"

print(greet_user())
print(greet_user("Aaditya"))




def calculate_average(numbers: list[int]) -> float:
    if not numbers:
        return 0.0 # if someone calls calculate_average([]) it will return 0.0 instead of raising an error
     
    average = sum(numbers) / len(numbers)
    return average

print(calculate_average([10, 20, 30, 40, 50]))  # Output: 30.0




def get_employee_info(
        employee_id: int|str,
        name: str,
        department: str | None = None) -> dict[str, int| str | None]:
    info = {
        "employee_id": employee_id,
        "name": name,
        "department": department
        }
    return info

print(get_employee_info(101, "Aaditya", "Engineering"))
print(get_employee_info("EMP-102", "John"))

