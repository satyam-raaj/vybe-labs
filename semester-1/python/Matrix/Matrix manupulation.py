import numpy as np
rows =(int(input("Enter the no. of rows")))
col =(int(input("Enter the no. of columns")))
x=[]

for i in range (rows):
      a=[] 

      for j in range(col):

            val=int(input(f"Enter the element at [{i+1}][{j+1}]:")) 

            a. append(val)
      x.append(a)
matrix=np.array(x)
print("Your matrix is ",x)
print("", matrix)

if (rows==col):
      print("Determinant of matrix is", np.linalg.det(matrix))
      print("Invese of matrix is",np.linalg.inv(matrix))
else:
      print("Invalid matrix manipulation")   