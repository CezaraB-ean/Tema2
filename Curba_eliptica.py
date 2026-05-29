import numpy as np
import matplotlib.pyplot as plt

# Coeficientii curbei
a = -2
b = 1

# Valori pentru x
x = np.linspace( -3, 3, 3000)

# Calculam partea din interiorul radicalului
y2 = x**3 + a*x + b

# Pastram doar valorile pozitive
x_valid = x[y2 >= 0]
y_valid = np.sqrt(y2[y2 >= 0])

# Desenam curba
plt.plot(x_valid, y_valid, 'b')
plt.plot(x_valid, -y_valid, 'b')

plt.title("Curba Eliptica")
plt.xlabel("x")
plt.ylabel("y")
plt.grid(True)

plt.show()