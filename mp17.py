#find grade based on percentage of student
rno= int(input('Enter roll no: '))
name=input('Enter student name: ')
per= float(input("Enter student percentage: "))
#indentation is mandatory in python
if per>=70:
    print(f'Rno= {rno} Name= {name}, you passed the exam')
else:
    print(f'Rno= {rno} Name= {name}, you failed the exam')