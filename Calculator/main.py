from arithmetic import add,divide,mul,sub
from advance import factorial,power

print("-----Simple Calculator-----")
print("Choices: ")
print("1.Add")
print("2.Subtract")
print("3.Multiply")
print("4.Divide")
print("5.Factorial")
print("6.Power")
choice = int(input("Enter your choice: "))
if choice in [1,2,3,4,6]:
    a = int(input("Enter first number:"))
    b = int(input("Enter second number: "))
if choice ==1:
    print(f"The result of {a} + {b} is {add.add_number(a,b)}")
elif choice ==2:
    print(f"The result  of {a} - {b} is {sub.sub_number(a,b)}")
elif choice ==3:
    print(f"The result of {a} * {b} is {mul.mul_number(a,b)}")
elif choice ==4:
    print(f"The result of {a} / {b} is {divide.div_number(a,b)}")
elif choice ==5:
    a= int(input("Enter a number: "))
    print(f"The result {a}! is {factorial.calculate_factorial(a)}")
elif choice ==6:
    print(f"The result {a} ^ {b} is {power.calculate_power(a,b)}")
else:
    print("Invalid choice!")