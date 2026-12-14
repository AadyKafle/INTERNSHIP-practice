def greet():
    print("Hello Aaditya!")


def my_decorator(func):

    def wrapper():
        print("Before")
        func()
        print("After")

    return wrapper


greet = my_decorator(greet)

x = greet()
print(x)
print(greet.__name__)  # Output: wrapper


# for passign arguments to the decorator


def test(*args):
    print(args)


test(10, 20, 30)
test("Aaditya", 25)
test(100)


# args becomes a tuple containing all the positional arguments.
# loop through it
def test2(*args):
    for value in args:
        print(value)


test(10, 20, 30)

# **kwargs allows a function to accept any number of keyword arguments (arguments passed using parameter names).


def test3(**kwargs):
    print(kwargs)


test3(name="Aaditya", age=25, city="Lalitpur")


def test4(**kwargs):
    print(kwargs["name"])
    print(kwargs["age"])


test4(name="Aaditya", age=25)


# combined


def test5(*args, **kwargs):
    print("Positional:", args)
    print("Keyword:", kwargs)


test5(10, 20, name="Aaditya", city="Lalitpur")


# use as decorator
def my_decorator1(func):
    def wrapper(*args, **kwargs):
        print("Before function")

        result = func(*args, **kwargs)

        print("After function")

        return result

    return wrapper


def greet(name):
    print(f"Hello, {name}!")


greet = my_decorator1(greet)
greet("Aaditya")
