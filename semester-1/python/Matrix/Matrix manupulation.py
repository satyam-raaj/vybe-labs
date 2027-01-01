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


"""Enter the no. of rows2
Enter the no. of columns2
Enter the element at [1][1]:1
Enter the element at [1][2]:10
Enter the element at [2][1]:11
Enter the element at [2][2]:12
Your matrix is  [[1, 10], [11, 12]]
 [[ 1 10]
 [11 12]]
Determinant of matrix is -98.00000000000004
Invese of matrix is [[-0.12244898  0.10204082]
 [ 0.1122449  -0.01020408]]"""