import numpy as np
#create 1D array using numpy
marks = np.array([10,25,40,36,67])
print(marks)

#create 2D array using numpy
marks=np.array([[10,25,40,36,67],[80,85,40,76,37],[20,30,40,50,60]])
print(marks)
print(marks.ndim)
print(marks.shape)
print(marks.size)
print(marks.dtype)

#Array functions
print(np.zeros((3,4)))
print(np.ones((3,3)))
print(np.arange(10))

#indexing and slicing
print(marks[0])#marks of first student
print(marks[:,1])
print(marks[1,2])

#mathematical operations 
print(marks + 2)
print(marks - 3)
print(marks * 2)
print(marks / 2)
print(marks ** 2)
print(np.sqrt(marks))

#Aggregation functions 
print(marks.sum())
print(marks.mean())
print(marks.max())
print(marks.min())

#Axis operations
print(marks.mean(axis=0)) #subject wise mean
print(marks.mean(axis=1)) #student wise mean

