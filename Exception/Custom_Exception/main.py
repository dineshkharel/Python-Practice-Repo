from amount_exception import AmountException
try:
    amount= int(input("Enter an amount:"))
    if amount<= 0 :
        raise AmountException("The amount should not be less than 0.")
    else:
        print("The amount is ",amount)
except AmountException as ae:
    print(ae)