n=int(input("Enter the number of * to print the pyramid:"))
rev=(input("Do you want to print the pyramid in reverse order? (y/n):"))
if rev=='y' or rev=='Y':
    for i in range(n,0,-1):
        print(" " * (n-i) + "* " * i)
elif rev=='n' or rev=='N':
    for j in range(1,n+1):
        print(" " * (n-j) + "* " * j)


'''Enter the number of * to print the pyramid:5
Do you want to print the pyramid in reverse order? (y/n):y
* * * * * 
 * * * * 
  * * * 
   * * 
    * '''