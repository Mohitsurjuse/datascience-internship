#calculate student results
rno = int(input("Enter roll no: "))
name = input("Enter student name: ")
phy = int(input("Enter physics marks: "))
chem = int(input("Enter chemistry marks: "))
maths = int(input("Enter maths marks: "))
gt=phy+chem+maths
per=gt/3.0
#commonly used print method
print(f'Rno = {rno} Name= {name} Gt = {gt} Per = {per: .2f}% ')
print('Rno = {:d} Name = {:s} Gt = {:d} Percentage = {:.2f} %'.format(rno,name,gt,per))      