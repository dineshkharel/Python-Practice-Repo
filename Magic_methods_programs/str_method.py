class Student:
    def __init__(self, name, age, email):
        self.name = name
        self.age = age
        self.email = email

    def __str__(self):
        return f"Student Name: {self.name}, Age: {self.age}, Email: {self.email}"

s = Student("Dinesh Kharel",20,"dineshkharel19@gmail.com")
print(s) # This will call the __str__ method and print a user-friendly string representation of the object