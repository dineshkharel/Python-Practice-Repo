def log_decorator(func):
    def wrapper(*args,**kwargs):
        print(f"[LOG] Function {func.__name__} is called with arguments args ={args},kwargs= {kwargs}")
        result= func(*args,**kwargs)
        print(f"[LOG] Function {func.__name__} returned {result}")
        return result
    return wrapper

@log_decorator
def add (a,b):
    return a+b

add(5,4)