import numpy
import numpy as np
#initializing Array
#1.zeros()
a=np.zeros(3)
print(a)

#we can get rows & columns with zero
a=np.zeros([2,6,6,8])
print(a)

#2.full()
a=np.full([2,6],2)
print(a)

#3.random.rand()
a=np.random.rand(2,4)
print(a)

#4.ones() : all values filled with 1
a=np.ones([2,4,5,6,7])
print(a)

#5.eye(): diagnoal elements 1 , remaining zero
a=np.eye(7)
print(a)



# Numerical Ranges

#1.arange(srart,end,step)
a=np.arange(10,20,3)
print(a)

a=np.arange(10,20,3,dtype=float)
print(a)


#2.reshape(): we can convert single dimensions in to multi dimensions
a=np.arange(10,70,10)
print(a)
b=a.reshape(2,3) # reshape
print(b)

#3.linespace(start,stop,intervells,endpoint=False,):
#20 intervells means 20 equal parts from 0 t0 100
a=np.linspace(0,100,20,endpoint=False,retstep=True)
print(a)

#4.logspace()
a=np.logspace(1,10,10,base=2)
print(a)


