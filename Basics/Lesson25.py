# The most widely used packages for scientific computing application are: 
# numpy(numerical python), scipy(scientific python) and matplotlib(used for plotting purposes) 
# scikit-learn  is quite popular for machine learning applications
# numpy is the numerial python packages that offers numerical foundation upon which more sophisticated numerical methods rely on. 
# It provides high-dimension array objects, matric operations, random numbers and many other numerical capabilities.
print("--------------------------------------------------")
import numpy as np

# inputting an array
arr =  np.array([[1,2,3],[4,5,6],[7,8,9]])
print(f'Arr :\n{arr}')
print(f'\nDimension of arr : {arr.ndim}')
print(f'Shape of arr : {arr.shape}')
print(f'No. of elements in arr : {arr.size}')
print(f'Data type of arr: {arr.dtype}')

#Accessing array elements
# row 1 column 1
print(f'First element : {arr[0,0]}') 
# 2nd row
print(f'The second row : {arr[1,:]}')
# 1st and 2nd rows, all columns
print(f'First and second rows, all column elements : {arr[0:2,:]}')
# all rows, 2nd and 3rd column
print(f'All row elements of second and third column : {arr[:,1:3]}')    # 1:3 = [1,3)

#Numpy array are mutable
# 3 by 3 zero matrix
A = np.zeros((3,3))
print(f'Array A: {A}')
B = A   # B is a reference to array A
B[0,0] = 1
print(f'Copy of A : {B}')
print(f'Array A : {A}')

# numpy provides functions for creating special arrays
x = np.arange(0,1,0.1)  # upper bound is not inclusive
print(f'Equally spaces entries with increment with 0.1 : {x}')
y = np.linspace(0,3,6)  # upper bound is inclusive
print(f'Six equally spaced entries in the give range of [0,3] : {y}')

# 3 by 3 random array
R = np.random.random((3,3))
print(f'Random matrix R :\n{R}')
# 3 by 3 with entries 1
W = np.ones((3,3))
print(f'Matrix W :\n{W}')
#3 by 3 identity matrix
I = np.eye(3)
print(f'Identity matrix of size 3 by 3 :\n{I}')

#Some operations on arrays
newArr01 = np.array([[1,2,3],[4,5,6]])
print(f'2 by 3 array(newArr01) :\n{newArr01}')
newArr02 =  newArr01.reshape((3,2))     #as long as the number of elements remain the same
print(f'3 by 2 array(newArr02) :\n{newArr02}')

#Matrix Arithmetics
#Transpose
print(f'Transpose of newArr01 :\n{newArr01.T}') # output is different in comparison to reshaping
#Scalar multiplication
print(f'3*newArr01 + 5 :\n{3*newArr01+5}')
print(f' newArr01 * newArr02 :\n{np.dot(newArr01,newArr02)}')
print(f' newArr02 * newArr01 :\n{np.dot(newArr02,newArr01)}')

#Vector Arithemtics
u = [1,2,3]
v = [4,5,6]
#numpy automatically converts lists into vectors
print(f'Inner product : {np.inner(u,v)}')
print(f'Outer product : {np.outer(u,v)}')

#Reading and writing numpy arrays to text files
C = np.random.random((3,3))
print(f'Random matrix C :\n{C}')
#saves to a text file
np.savetxt("random-array-C.txt", C)
# read from a text file
D = np.loadtxt("random-array-C.txt")
print(f'Load array from file :\n{D}')

# linear algebra module numpy.linalg has functions such as 
# Solve(A,b) to solve full rank linear system Ax= b, 
# lstsq(A,b) to solve a least squares problem ||Ax-b||2,
# qr to compute QR factorization
# FFT(fast fourier transformation) module numpy.fft has functions such as fft and ifft to do DFT and inverse IDFT
# https://numpy.org/doc/stable/user/index.html#user

# Assignment
print("-------------------------Assignment-------------------------")
import numpy as np
newArray = np.arange(1, 11, 1)
print(f"Array for the specified range: {newArray}")
print(f"Sum of all elements: {newArray.sum()}")
print(f"Mean of all elements: {newArray.mean()}")
print(f"Standard deviation of all elements: {newArray.std()}")
print("-------------------------End of Assignment-------------------------")
