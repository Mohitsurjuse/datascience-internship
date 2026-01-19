#use of print() and input() function in python
#simple interest calculation sim = (principle amount * years * rate)/100
pa=int(input('Enter principal amount= ')) #50000
years= int(input('Enter number of years= ')) #5
rate= float(input('Enter rate of interest= ')) #10.5
sim=(pa*years*rate)/100
#1 print() as concatenation method
print('Amt= ' +str(pa) + ', Years= ' +str(years) + ', Rate= ' +str(rate) + ', Simple interest = ' +str(sim))
      
#2 print() with comma as data separator
print('Amt = ',pa,'Years = ',years,'Rate = ',rate,'Simple Interest = ',sim)

      
#3 print() with formatted string
print(f'Amt = {pa} Years = {years} Rate = {rate} Simple Interest = {sim}')
#most ideal method

#4 print() with format() method without index place holders
print('Amt ={} years ={} rate ={} simple interest ={}'.format(pa,years,rate,sim))

#5 print() with format() method with index place holders
print('Amt ={0} years ={1} rate ={2} simple interest ={4}'.format(pa,years,rate,sim))

#6 print() with placeholders with data types
print('Amt ={:d} years ={:d} rate ={:f} simple interest ={:f}'.format(pa,years,rate,sim))