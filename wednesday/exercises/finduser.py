userlist = {
    111: 'Alice',
    112: 'Bob',
    113: 'Charlie'
}

def find_user(user_id: int) -> str | None:

    if user_id in userlist:
        return f"User found: {userlist[user_id]}"
    else:
        return None


print(find_user(112))
print(find_user(999))




def calculate_total(num : list[int|float]) -> float:
    if not num:
        return 0.0
    else:
        return float(sum(num))


print(calculate_total([1,2,3]))





def create_profile(
    name: str,
    age: int,
    email: str | None = None
) -> dict[str, str | int | None]:

    profile: dict[str, str | int | None] = {
        'name': name,
        'age': age,
        'email': email
    }

    return profile


print(create_profile("Aaditya", 23, "akafle99@gmail.com"))

print(create_profile("John", 25))