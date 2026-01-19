#Volume of cylinder using formatted print and format function
#vol = 3.14 *(rad*rad) *ht
pi=3.14
rad=7.5
ht=10
#{} is empty
#unindexed place holders using format function
vol= pi*(rad*rad)*ht
print("Radius= {}\n Height={}\n Volume of Cylinder={}".format(rad,ht,vol))

#indexed place holders using format function
print('Radius= {0} Height= {1} Volume of Cylinder={2}'.format(rad,ht,vol))