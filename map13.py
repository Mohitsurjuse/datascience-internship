#input() function to take user input
name=input("Enter you name: ")
age=int(input("Enter your age: "))
per=float(input("Enter your percentage: "))
print('Name = {:s}\n Age = {:d}\n Percentage ={:.2f}'.format(name,age,per))