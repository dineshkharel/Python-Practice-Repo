# number = int(input("Enter a number: "))
# print(f"Printing the table of {number}:")
# for i in range(1 ,11):
#     print(f"{number} * {i} =",number*i)


l = ["Harry", "Soham", "Sachin","Rahul"]
for i in range(0,len(l)):
    name= l[i]
    if("s" in name.lower()):
        print(f"Hello,{l[i]}")


number = int(input("Enter a number: "))
i = 1
while ( i<=10):
    print(f"{ number} * {i} ==", number * i)
    i=i +1
