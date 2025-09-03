import numpy
import numpy as np

#0-Dimensional
a=np.array(7)
print(a)


#1-Dimensional_array
a=np.array([7,3,4])
print(a)


#2-Dimensional_array
a=np.array([[7,3,4],[3,5,6]])
print(a)

#we can access 5

b=a[1][1]
print(b)

#3-dim:collection 2 dim
a=np.array([[[7,3,4],[3,5,6]],[[70,35,40],[39,75,66]]])
print(a)

c=a[0][1][0]
print(c)