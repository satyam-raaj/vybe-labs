L1=eval(input("Enter the list:"))

cube=[]
for i in L1:
    if type(i)==int and i%2==0:
        cube.append(i**3)
print("Cube of the even integer is:",cube)



L2=eval(input("Enter the list:"))
cubes=[i**3 for i in L2 if type(i)==int and i%2==0]
print("Cube of the even integer is:",cubes)


"""Enter the list:5,10,15,20,40
Cube of the even integer is: [1000, 8000, 64000]
Enter the list:5,10,15,20,40
Cube of the even integer is: [1000, 8000, 64000]"""