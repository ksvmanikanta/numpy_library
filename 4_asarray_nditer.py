import numpy
import numpy as np
a=[7,8,9] #array
b=np.asarray(a,dtype=float)
print(b)

a=[[7,8,9],[55,77,66]] #array
b=np.asarray(a,dtype=int,order="C") # row major order  
for i in np.nditer(b):
    print(i)
    print(b)  # column major order 

#output
#7
#8
#9
#55
#77
#66

