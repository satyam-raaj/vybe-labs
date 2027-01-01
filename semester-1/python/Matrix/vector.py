import numpy as np
v1= np.array([1, 2, 3]) 
v2= np.array([4, 5, 6]) 
print("Vector 1:", v1)
print("Vector 2:", v2)
v_add= v1 + v2
print("Addition of vectors:", v_add)
v_sub= v1 - v2
print("Subtraction of vectors:", v_sub)
scalar=3
v_scalar= v1 * scalar
print("Scalar multiplication of vector 1 by", scalar, ":", v_scalar)
V_mult=v1 * v2
print("Element-wise multiplication of vectors:", V_mult)
dot_product= np.dot(v1, v2)
print("Dot product of vectors:", dot_product)

"""Vector 1: [1 2 3]
Vector 2: [4 5 6]
Addition of vectors: [5 7 9]
Subtraction of vectors: [-3 -3 -3]
Scalar multiplication of vector 1 by 3 : [3 6 9]
Element-wise multiplication of vectors: [ 4 10 18]
Dot product of vectors: 32"""