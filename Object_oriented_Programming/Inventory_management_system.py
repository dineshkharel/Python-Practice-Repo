class Product:

    def __init__(self,pname,price):
        self.name=pname
        self.price=price

    def display_info(self):
        print(f"Product:{self.name},Price: {self.price}")
    
class Electronics(Product):
    __warranty_years:str # Defining private variable (Encapsulation)

    def __init__(self, pname, price,yrs):
        super().__init__(pname, price)  # Calling parent class constructor
        self.__warranty_years=yrs

    def display_info(self): # Polymorphism (Method overriding)
        print(f"Product:{self.name}, Price:{self.price},Warranty: {self.__warranty_years}")


class Clothing(Product):
    _size:int
    def __init__(self, pname, price,size):
        super().__init__(pname, price)
        self._size= size
    
    def display_info(self):
        print(f"Product:{self.name}, Price:{self.price},Size: {self._size}")


e= Electronics("Laptop","Rs 100000","2 Years")
e.display_info()

c = Clothing("Jacket"," Rs 2000", 42)
c.display_info()
