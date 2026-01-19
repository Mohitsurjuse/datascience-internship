#another example of while loop to add all no from 1 to 10
#sum= 1+2+3+4+5+6+7+8+9+10=55
i=1
sum=0
while i<=10:
    print(i,end=' ') #print value of i on same line
    sum=sum+i #add value of i to sum
    i=i+1 #increment i by 1
print(f"\n Sum of no from 1 to 10 is {sum}")