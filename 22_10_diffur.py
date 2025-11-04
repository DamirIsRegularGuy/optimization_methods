import numpy as np
from scipy.integrate import odeint

def diffurSystem(a, t):
    x = a[0]
    z = a[1]
    dxdt = z
    dzdt = np.sin(t) - np.cos(x)

    return [dxdt, dzdt]

t = np.linspace(0, np.pi/2, 101)
y0 = [0, 0.55]

sol = odeint(diffurSystem, y0, t)
print(sol)

import matplotlib.pyplot as plt
plt.plot(t, sol[:, 0], 'b', label='x(t)')
plt.plot(t, sol[:, 1], 'g', label='z(t)')
plt.legend(loc='best')
plt.xlabel('t')
plt.grid()
plt.show()