# A program to check whether a number is positive , negative or zero.

# number = int(input("Enter a number: "))
# if number > 0:
#     print("Entered number is positive.")
# elif number==0:
#     print("Entered number is zero.")
# else:
#     print("Entered number is negative")

# A program to check whether a number is even or odd.

# num = int(input("Enter a number: "))
# if num % 2 == 0:
#     print("The number is even")
# else:
#     print("The number is odd")

# Write a program to find whether a number is prime or not.

num = int ( input("Enter a number: "))
count =0
for i in range(1 , num+1 ):
    div= num % i
    if div == 0 :
        count = count +1

if count ==2:
    print("The number is prime.")
else:
    print("The number is not prime")    