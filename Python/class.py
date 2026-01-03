# class Programmer:
#     def __init__(self,name, language):
#         self.name=name
#         self.language=language
#         self.office="Microsoft"
#     def show(self):
#         print(f"Name: {self.name},Language:{self.language},Company:{self.office}")
# Dinesh = Programmer("Dinesh","Python")
# Dinesh.show()

class Calculator:

    def square(self, num):
        return num**2

    def cube(self, num):
        return num**3
    
    def square_root(self, num):
        power = 1/2
        return num**power
    
cal = Calculator()
print(f"The result id {cal.square(2)}")
print(f"The result id {cal.cube(3)}")
print(f"The result id {cal.square_root(16)}")