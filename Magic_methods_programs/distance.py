class Distance:
    def __init__(self,foot,inches):
        self.foot = foot
        self.inches = inches
     
    def __str__(self):
        return f"Distance in meter is {self.foot} ft {self.inches} inch"
    
    def __add__(self,other):
        total_foot = self.foot+other.foot
        total_inches = self.inches+other.inches
        if total_inches >= 12:
            total_foot =total_foot + total_inches // 12
            total_inches= total_inches % 12

        return Distance(total_foot,total_inches)




t = Distance(4,5)+ Distance(4,10)# automatically calls def __add Method
print(t)
