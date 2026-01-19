#calculator in python
a= int(input("Enter first number: "))
op= input("Enter operator(+,-,*,/): ")
b= int(input("Enter second number: "))
if op =='+':
    result=a+b
    print(f"The sum of {a} and {b} is {result}")
elif op =='-':
    result=a-b
    print(f"The difference of {a} and {b} is {result}")
elif op =='*':
    result=a*b
    print(f"The product of {a} and {b} is {result}")
elif op =='/':
    result=a/b
    print(f"The division of {a} and {b} is {result}")
else :
    print('Invalid operator')