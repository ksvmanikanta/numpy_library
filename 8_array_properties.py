import numpy
import numpy as np

#SIZE:  np.size(array)
#SHAPE:  np.shape(array)
#DTYPE:  np.dtype(array)


#size
a=np.arange(10,100,10)
print(a)

b=a.reshape(3,3)
print(b)

#1.we can find size
c=np.size(a)
print(c) # output 9

#2.shape
d=np.shape(a)
print(d)

#3.dtype()
b=a.dtype # not function it is a property
print(b)