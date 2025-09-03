import numpy
import numpy as np

a=np.array([[2,4,6],[5,3,6]])
b=np.array([[6,44,3],[2,7,8]])

#add
c=np.add(a,b)
print(c)

#subtract
c=np.subtract(a,b)
print(c)

#multiply
d=np.multiply(a,b)
print(d)


#divide
d=np.divide(a,b)
print(d)

#exp
d=np.exp(a)  #single argument
print(d)

d=np.exp(b)  #single argument
print(d)


#sqrt: square root of 
d=np.sqrt(a)
print(d)

d=np.sqrt(b)
print(d)

#equal

c=np.array_equal(a,b) 
print(c)  #output : true / false

#or
c=(a==b) #element wise
print(c)