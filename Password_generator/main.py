from generatorlogic import generator
length = int(input("Enter the lenght of the pass word you want to generate: "))
print(f"The generated password is: {generator.password_generator(length)}")

