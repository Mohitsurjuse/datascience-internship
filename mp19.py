#calculate tax on salary of employee
eno=int(input('Enter employee no. : '))
name= input('Enter employee name: ')
salary= float(input('Enter employee salary: '))
#Nested conditions
if salary<= 10000:
    tax = 0
elif salary<=20000:
    tax = 0.10*salary
elif salary<=30000:
    tax = 0.20*salary
else :
    tax= 0.30*salary
print(f'Eno={eno} Name= {name} Salary= {salary} Tax= {tax}')    
