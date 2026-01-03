try:
    a= int(input("Enter first number: "))
    b= int(input("Enter second number:"))
    divide = a/b
    print("The result of division is ",divide)
except ValueError as ve:
    print(ve)
except ZeroDivisionError as ze:
    print(ze)