def conversion(celcius):
    fahrenhetit= (celcius*(9/5))+32
    return fahrenhetit


temp= float(input("Enter temperature in celcius:"))
res= conversion(temp)
print(f"{temp} celcius is equal to {res} fahrenheit")