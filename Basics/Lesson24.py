# Description
print("--------------------------------------------------")
from Polynomial import Quadratic

quadPoly1 = Quadratic([1,2,3])     # 3x**2 + 2*x +1
quadPoly2 = Quadratic([1,2,3], -1) # x**2 + 2*x+ 1

print("Leading term of first quadratic :")
quadPoly1.leadingTerm.property()
print("Leading term of second quadratic :")
quadPoly2.leadingTerm.property()

from Polynomial import Monomial, Polynomial

mono =  Monomial()
print("Default monomial :")
mono.property()

poly = Polynomial([1,2,3,4,5])  # 1 +2x + 3x**2 + 4x**3 + 5x**4
print("Leading of the polynomial :")
poly.leadingTerm.property()


import math

a = math.cos(math.pi/3)
print(f"Cos(pi/3) = {a}")
b = math.exp(1)
print(f'e = {b}')
print(f'log(e) = {math.log(b)}')

# Assignment
print("-------------------------Assignment-------------------------")
import RandomNumber as rnd

lowerBound = int(input("Enter the lower bound of the range :"))
upperBound = int(input("Enter the upper bound of the range :"))

random = rnd.generate_random_number(lowerBound, upperBound)
print(f"a random number in the range :{random}")
print("-------------------------End of Assignment-------------------------")
