# """check version of numpy"""
import numpy as np
# print(np.__version__)
#
# """creating a ndarray"""
# array=np.array([1,2,3,4])
# array=array*2
# print(array)
# print(type(array))

# """dtype"""
# array1=np.array([1,2,3,4], dtype=np.int8)
# print(array1)
# print(array1.dtype)

"""multidimensional array"""
# a=np.array('a')
# b=np.array([1,2,3,4])
# c=np.array([[1,2,3],
#             [4,5,6],
#             [7,8,9]])
# d=np.array([ [[1,2],
#               [3,4]],
#              [[5,6],
#               [7,8]]])
# print(a.ndim)
# print(b.ndim)
# print(c.ndim)
# print(d.ndim)
# print(c.shape)
# print(d[0][1][1])
# print(d[0,0,0])

"""reshape"""
array2=np.array([1,2,3,4,5,6,7,8,9,1,2,3])
array2=array2.reshape(4,3)
array2=array2.reshape(2,2,3)
array2=array2.reshape(-1,1)
array2=array2.reshape(1,-1)
print(array2)

"""numpy functions"""

a1=np.zeros(10)
a1=np.zeros((2,3))
print(a1)
a2=np.ones(10)
a2=np.ones((2,3))
print(a2)

a3=np.full((2,3),4)
print(a3)