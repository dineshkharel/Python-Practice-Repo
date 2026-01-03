def greatest(a,b,c):
    if (a>b)and(b>c):
        return a
    elif (b>a)and(a>c):
        return b
    else:
        return c
    
first = int( input("Enter number:"))
second = int( input("Enter number:"))
third = int( input("Enter number:"))
result = greatest(first,second,third)
print(f"The greatest number is {result}")