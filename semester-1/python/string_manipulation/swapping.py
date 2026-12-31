s1= input("Enter first string: ")
s2=input("Enter second string: ")

n=int(input("Enter number of characters to swap: "))


s1, s2 = s2[:n] + s1[n:], s1[:n] + s2[n:]

print("String 1 after swapping:", s1)
print("String 2 after swapping:", s2)