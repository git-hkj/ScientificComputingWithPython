# Numpy has become the de factor standard package for general scientific programming in Python. 
# Its core object is the ndarray, a multidimensional array of single daty type, which can be sorted, reshaped, 
# subject to mathematical operations and statistical analysis, written to and read from file and much more.
# Numpy advantages : 
#   -> they are implemented as precompiled C code and so approach the speed of execution of a program written in C itself
#   -> it supports vectorization: a single operation can be carried out on an entire array, rather than requiring an explicit loop over the array's element
print("--------------------------------------------------")




# Assignment
print("-------------------------Assignment-------------------------")
import numpy as np
array_a = np.arange(1, 11)
array_b = np.arange(10, 0, -1)

# NumPy elementwise multiplication
numpy_product = array_a * array_b

# Equivalent core Python implementation
python_product = []
for i in range(len(array_a)):
	python_product.append(array_a[i] * array_b[i])

print("NumPy product:", numpy_product)
print("Core Python product:", python_product)
print("Results match:", numpy_product.tolist() == python_product)
print("-------------------------End of Assignment-------------------------")
