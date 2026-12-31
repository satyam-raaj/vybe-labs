t1=eval(input("Enter a tuple: "))
mid=len(t1)//2
l1=list(t1[:mid])
print("First half of the tuple is:",l1)
l2=list(t1[mid:])
print("Second half of the tuple is:",l2)
l3=[]
for i in t1:
    if type(i)==int and i%2==0:
        l3.append(i)
print("The even numbers in the tuple are:",l3)

t2=eval(input("enter the new tuple"))
sum=t1+t2
print("The new tuple is:",sum)
print("The maximum number in the tuple is:",max(sum))
print("The minimum number in the tuple is:",min(sum))


