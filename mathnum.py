import numpy as np

array =np.array([1,2,3,4,5], dtype=np.int64)

my_2d_array = np.array([[1,2,3,4],
                        [5,6,7,8]],
                       dtype=np.int64)

my_3d_array=np.array([
    [[1,2],[3,4]],
    [[5,6],[7,8]],
    [[9,10],[11,12]]
],dtype=np.int64)

print("printing 1d array")
print(array)
print("printing 2d array")
print(my_2d_array)
print("printing 3d array")
print(my_3d_array)
#max
print("Max value in 1D array:", np.max(array))
print("Max value in 2D array:", np.max(my_2d_array))
print("Max value in 3D array:", np.max(my_3d_array))
#min
print("Min value in 1D array:", np.min(array))
print("Min value in 2D array:", np.min(my_2d_array))
print("Min value in 3D array:", np.min(my_3d_array))
#mean 
print("Mean value in 1D array:", np.mean(array))
print("Mean value in 2D array:", np.mean(my_2d_array))  
print("Mean value in 3D array:", np.mean(my_3d_array))
#sum
print("Sum of values in 1D array:", np.sum(array))
print("Sum of values in 2D array:", np.sum(my_2d_array))
print("Sum of values in 3D array:", np.sum(my_3d_array))


