import numpy
import numpy as np
a=np.array([[7,8,9],[4,5,6]])
print(a)
#1.accessing
b=a[1][1]
print(b)

#2.slicing: extracting some portion of data
s=np.arange(10,100,10)
print(s)
p=s[2:5]
print(p)

#3.copy()
b=np.copy(a)
print(b)

#4.view : same like copy but access like  reference
c=b.view()
print(c)

#5.sort : ascending

a=np.array([20,5,90,67,55,34,89,99,56,78])
b=np.sort(a)
print(b)
#  axis=o sorting can be done in row wise
#  axis=1 sorting can be done in column wise
a=np.array([[40,56,34],[56,10,79]])
b=np.sort(a,axis=0  )
print(b)

#own dataset 
d=np.dtype([("name","S1"),("perce",float)])
marks=np.array([("ramesh",97),("hari",90),("vinayaka",99)],dtype=d)
print(marks)
c=np.sort(marks)
print(c)

#reshape
r=np.arange(10,130,10)
print(r)
reshap=r.reshape(4,3 )
print(reshap)

#append : combine 2 arrays

a=np.array([7,8,9])
b=np.array([45,65,6])
c=np.append(a,b)
print(c)

a=np.array([[7,8,9],[34,56,78]])
b=np.array([[5,9,89],[65,89,65]])
c=np.append(a,b).reshape(4,3) # rows/column
d=np.sort(c)
print(d)

# insert:  np.insert(array,index,adding elements)
c=np.insert(a,3,35)# we can insert the value of 35 in a index of 3
print(c)
#add multiple elements
c=np.insert(a,3,[35,45,78,67,55,44,33,22])
print(c)

#delete : np.insert(array,index deleting elements)
d=np.delete(a,1)
print(d)




#joinings

# concatenation  ; joining purpose
concat=np.concatenate((a,b),axis=1) #axis=0 :row wise operations
print(concat)                       #axis=1 :column wise operations


#stack also concatination 
sta=np.stack((a,b)) 
print(sta)
#vstack
sta=np.vstack((a,b)) # verical results
print(sta)
#hstack
sta=np.hstack((a,b)) # horizontal resu
print(sta)
#dstack
sta=np.dstack((a,b)) 
print(sta)

#split(array,no.of equal divi)
x=np.arange(10,110,10)
print(x)
y=np.split(x,5)
print(y)


#where
a=np.arange(10,130,10).reshape(4,3)
print(a)
b=np.where(a==80)
print(b)

#searchsorted(array,index)
a=np.array([7,8,9,10,11,12])
b=np.searchsorted(a,[8,11])
print(b)

