class person:
    _maritalstatus:bool
    def __init__(self,name,age,gender,married):
        self.name:str =name
        self.age:int = age
        self.gender:str =gender
        self._maritalstatus=married

    def display(self):
        print(f"""Name: {self.name}
Age={self.age}
Gender={self.gender}
Married:{self._maritalstatus}""")

p1= person("Dinesh kharel",21,"Male",True)
p1.display()