n=int(input("Enter the number: "))

def is_prime(n):

    if n<=1:
        return False
    for i in range(2,int(n**0.5)+1):

        if n%i ==0:
            return False
    return True

if is_prime(n):
    print("Your number is prime",n)
else:
    print("Your number is not prime")
for j in range(2,n+1):
    if is_prime(j):
        print ("All the prime nos, till your number is ",j)

count=0
number=n
while count <n:
    if is_prime(number):
        print(number)
        count-count+1
    number+-1

    