#Factorial of n using while loop
#n=5, fact=1*2*3*4*5=120
n=int(input("Enter a number to find factorial: "))
fact=1
i=1
while i<=n:
    fact=fact*i
    i=i+1
print(f"Factorial of {n} is {fact}")