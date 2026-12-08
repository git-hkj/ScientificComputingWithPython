class Monomial():
    '''
    A class of monomial
    '''
    def __init__(self,a=1,n=0):
        self.a = a
        self.n = n
        
    def property(self):
        if self.a > 0:
            print("Positive coefficient :", self.a)
        if self.a < 0:
            print("Negative coefficient :", self.a)
        if self.a == 0:
            print("Zero coefficient :", self.a)
        if self.n%2 == 0:
            print("Even power :", self.n)
        else:
            print("Odd power :", self.n)

#|<------------------------------------------------------------------------->|#

class Polynomial():
    '''
    A class of polynomial
    '''
    count = 0
    def __init__(self, coefficients):
        Polynomial.count += 1
        self.coeff = coefficients
        n =  len(coefficients)-1
        a = coefficients[n]
        self.leadingTerm =  Monomial(a,n)  

    def __del__(self):
        Polynomial.count -= 1

    def degree(self):
        return len(self.coeff)
    
    def evaluate(self,x):
        n = self.degree()
        p = []
        for xi in x:
            s =0
            for k in range(0,n+1):
                s += self.coeff[k]*xi**k
                p.append(s)
        return p

#|<------------------------------------------------------------------------->|#

class Quadratic(Polynomial):
    '''
    A class of quadratic derived from polynomial
    '''
    def __init__(self, coefficients, powerIncrease=1):
        super().__init__(coefficients)
        self.leadingTerm   = Monomial(coefficients[2],2)
        # power_increase : attribute specific to the child class
        self.powerIncrease = powerIncrease
        if powerIncrease == -1:
            self.leadingTerm = Monomial(coefficients[0],2)

    def degree(self):
        return 2

    def roots(self):
        c = self.coeff[0]
        b = self.coeff[1]
        a = self.coeff[2]
        if self.powerIncrease == -1:
             c = self.coeff[2]
             a = self.coeff[0]
        discriminant =  b**2 - 4*a*c
        r1= (-b + discriminant**0.5)/(2*a)
        r2= (-b - discriminant**0.5)/(2*a)
        return r1, r2
