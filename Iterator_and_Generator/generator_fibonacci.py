
def fibonacci(n):
    a,b =0,1
    for i in range(n):
        yield a
        a,b =b ,b+a

try:
    n =int(input("Enter the number up to which you want to display fibonacci series: "))
    for num in fibonacci(n):
        print(num)
except Exception as e:
    print(e)