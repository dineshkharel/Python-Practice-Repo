from abc import ABC,abstractmethod

class Parent(ABC):
    @abstractmethod
    def show(self):
        print(" This is parent class")


class first_Child(Parent):
    def show(self):
        print("This is first child class")

class second_Child(Parent):
    def show(self):
        print("This is second child class")


f= first_Child()
f.show()
s= second_Child()
s.show()