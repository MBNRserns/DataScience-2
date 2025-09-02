#Numpy
import numpy as np
a=np.array([1,2,3,4,5,6,7,8,9,10])

#Positive indext starts with 0
print(a[6])
#Negative index starts with -1
print(a[-3])
#Slicing operator
print(a[3:6])
print(a[0:5])
#nothing = by default from the start/end
print(a[:5])
print(a[5:])
#(a[start value, stop value, step size])
print(a[0:10:2])
#reverse array
print(a[::-1])

b=np.array([[1,2,3],[4,5,6],[7,8,9]])
print(b)
print(b[1,1])
print(b[1][1])
print(b[0:2,0:2])
print(b[1:3,1:3])

c=np.arange(1,50).reshape(7,7)
print(c)
print(c[2:5,2:5])

d=np.array([1,2,3,4,5,6,7,8,9,10])
#% -> modulus operater -> gives remainder 
evenarray=d[d%2==0]
print(evenarray)
oddarray=d[d%2!=0]
print(oddarray)
#check if number is present in array
print(d[d==5])
print(d[d==500])
#selecting by index
print(d[[2,4,6]])
#print numbers less than 5
print(d[d<5])

#adding arrays together
e=np.array([1,2,3,4,5])
f=np.array([6,7,8,9,10])
result=e+f
print(result)

def LinearEquations(x):
    y=(2*x)+3
    print(y)
LinearEquations(2)

g=np.array([1,2,3,4,5])
LinearEquations(g)

h=np.random.permutation(np.arange(16)).reshape(4,4)
print(h)