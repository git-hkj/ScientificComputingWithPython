# Matplotlib is a plotting library for Python that works with numpy
print("--------------------------------------------------")
import numpy as np
import matplotlib.pyplot as plt

#make data
x = np.linspace(0,10,100)
y1 = 4 + 2*np.sin(2*x)
y2 = 4 + 2*np.cos(2*x)

#plot
plt.plot(x,y1,'r-',linewidth=2, label='4+2sin(2x)')
plt.plot(x,y2,'b-.',linewidth=2, label='4+2cos(2x)')
plt.xlim([0,10])
plt.xticks(np.arange(0,11))
plt.ylim([0,8])
plt.yticks(np.arange(0,9))
plt.xlabel('x')
plt.ylabel('y')
plt.title('1D line plot')
plt.legend()
plt.savefig('LinePlot.pdf')

# Further documentation
# https://matplotlib.org/

# Assignment
print("-------------------------Assignment-------------------------")
# Example population data for a country over 10 years
years = list(range(2014, 2024))
population_millions = [50.0, 50.8, 51.5, 52.3, 53.0, 53.8, 54.6, 55.4, 56.2, 57.0]
plt.figure()
plt.plot(years, population_millions, marker="o")
plt.title("Population Growth Over 10 Years")
plt.xlabel("Year")
plt.ylabel("Population (millions)")
plt.grid(True)
plt.tight_layout()
plt.show()
print("-------------------------End of Assignment-------------------------")
