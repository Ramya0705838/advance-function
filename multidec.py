def decorator(func):
    def wrapper():
        print("before execution")
        func()
        print("after execution")
    return wrapper
def decorator(func):
    def wrapper():
        print("before execution")
        func()
        print("after execution")
    return wrapper