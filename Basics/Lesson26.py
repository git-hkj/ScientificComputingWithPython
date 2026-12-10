# Scipy is python library of algorithms and tolls that built upon numpy to work with arrays in numpy. 
# The Scipy library is the fundamental library for scientific computing in python. It provides many efficient and user-friendly interfaces for tasks
# numerical integration, linear algebra and optimization
print("--------------------------------------------------")
import numpy as np

#given A and b, solve for x
A = np.array([[3,2,0],[1,-1,0],[0,5,1]])
b = np.array([2,4,-1])

from scipy import linalg
x = linalg.solve(A,b)
print(f'X :\n{x}')
# checking if the solution is correct
print(np.dot(A,x)==b)
#Further documentation for SciPy 
# https://scipy.org/

# Assignment
print("-------------------------Assignment-------------------------")
from scipy.linalg import LinAlgError, solve

size = int(input("Enter the size of the square coefficient matrix: "))
if size <= 0:
	raise ValueError("The matrix size must be a positive integer.")

coefficients = []
for row in range(size):
	values = list(map(float, input(f"Enter the {size} coefficients for row {row + 1}, separated by spaces: ").split()))
	if len(values) != size:
		raise ValueError(f"Row {row + 1} must contain exactly {size} coefficients.")
	coefficients.append(values)

constants = list(map(float, input(f"Enter the {size} constants, separated by spaces: ").split()))
if len(constants) != size:
	raise ValueError(f"Enter exactly {size} constants.")

try:
	solution = solve(coefficients, constants)
	print("Coefficient matrix:", coefficients)
	print("Constants:", constants)
	print("Solution:", solution)
except LinAlgError as error:
	print("Could not solve the system:", error)
print("-------------------------End of Assignment-------------------------")
