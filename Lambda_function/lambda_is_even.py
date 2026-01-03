even_check = lambda x : True if x % 2 ==0 else False
num = int(input("Enter a number : "))
print(f"The number {num} is even? {even_check(num)}")  