#we format the sequence in to array we can use fromiter
import numpy
import numpy as np
a=[7,20,40,50]
b=np.fromiter(a,dtype="S1",count=3)
print(b)  