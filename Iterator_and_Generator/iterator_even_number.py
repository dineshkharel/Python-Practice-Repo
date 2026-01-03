
class Even_numbers:
     array =[]
     def __init__(self, arr):
          self.even=arr.copy()
          self.index = 0
     def __str__(self):
          return f"The elements are:{self.even}"
    
     def __iter__(self):
          self.index=0
          return self
     
     def __next__(self):
          while self.index < len(self.even):
               self.current= self.even[self.index]
               self.index +=1

               if self.current % 2 == 0:
                return self.current
               
          raise StopIteration
    
arr= [1,2,3,4,5,6,7,8]
E= Even_numbers(arr)
print(E)
 
for value in E:
    print(value)