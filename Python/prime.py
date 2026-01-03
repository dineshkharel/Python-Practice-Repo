num = int(input("Enter a number: "))
count = 0
for i in range(2, num-1):
    if(num % i)==0:
        print("The number is not prime")
        break
else:
    print("The number is prime")