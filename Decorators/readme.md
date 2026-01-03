## Decorators
 A decorator in Python is a special tool that allows you to add new features or modify the behavior of a function without changing the function’s actual code.
 ```python
 def my_decorator(func):
    def wrapper():
        print("Something extra before the function runs.")
        func()
        print("Something extra after the function runs.")
    return wrapper

@my_decorator
def say_hello():
    print("Hello!")

say_hello()
```


 ## A Program that shows how to use a Python decorator to log function calls.
``` python 
def log_decorator(func):
    def wrapper(*args,**kwargs):
        print(f"[LOG] Function {func.__name__} is called with arguments args ={args},kwargs= {kwargs}")
        result= func(*args,**kwargs)
        print(f"[LOG] Function {func.__name__} returned {result}")
        return result
    return wrapper
g
@log_decorator
def add (a,b):
    return a+b

add(6,4)
```

# Output
![alt text](image.png)