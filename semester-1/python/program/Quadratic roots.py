import cmath

a=float(input("Enter the value of a:"))
b=float(input("Enter the value of b:"))
c=float(input("Enter the value of c:"))

if a==0:
    print("Coefficient of a cannot be 0")
else:

    desc=(b*b)-(4*a*c)
    root1=(-b-cmath.sqrt(desc))/(2*a)
    root2=(-b+cmath.sqrt(desc))/(2*a)
    
    print("Root1 is",root1)
    print("Root2 is",root2)
        
        