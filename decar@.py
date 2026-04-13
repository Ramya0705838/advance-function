def decorator(func):
    def wrapper(name):
        print("before execution")
        func(name)
        print("after execution")
    return wrapper
@decorator
def greet(name):
    print(f"hello{name}")
greet("ramya")