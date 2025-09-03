import numpy
import numpy as np
a=b"Welcome to Numpy"
c=np.frombuffer(a,dtype="S1",count=4,offset=9)  #string representation
print(c)