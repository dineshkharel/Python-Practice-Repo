class Example:
    def __init__(self,data):
        self.arr=[]
        self.arr=data.copy()

    def __len__(self):
        return len(self.arr)
    
    def __str__(self):
        return(f"{self.arr}")
e = Example([12,13,14])
print(f"The length of array is {len(e)}")
print(e)