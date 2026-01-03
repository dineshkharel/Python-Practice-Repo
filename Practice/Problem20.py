check = True
password ="Dinesh"
while check:
    entered = input("Enter Your Password: ")
    if entered == password:
        print("login success")
        check = False
    else:
        print("Invalid password! Enter again")
        check = True