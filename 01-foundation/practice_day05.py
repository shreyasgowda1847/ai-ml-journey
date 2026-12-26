"""broadcasting"""
import numpy as np
array1=np.array([[1,2,3],
                [4,5,6],
                [7,8,9],
                [1,2,3]])
array2=np.array([[1],
                 [2],
                 [3],
                 [4]])
print(array1.shape)
print(array2.shape)
print(array1+array2)

"""vectorization"""
nums=[1,2,3,4,5]
result=[]
for n in nums:
    result.append(n*2)
print(result)

arr=np.array(nums)
result=arr*2
print(result)

import time
import numpy as np

nums = list(range(1_000_000))
arr = np.arange(1_000_000, dtype=np.int64)   # int64 so big numbers don't overflow

t = time.perf_counter()
total = 0
for n in nums:
    total += n * n
loop_time = time.perf_counter() - t

t = time.perf_counter()
total_np = (arr * arr).sum()
numpy_time = time.perf_counter() - t

print("loop :", loop_time)
print("numpy:", numpy_time)
print("speed-up:", loop_time / numpy_time)
