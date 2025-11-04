import numpy as np
from scipy.integrate import odeint

def diffurSystem(a, t, lam):
    x = a[0]
    z = a[1]
    dxdt = z
    dzdt = -lam * t * x

    return [dxdt, dzdt]

t = np.linspace(0, 1, 101)
lam = 68
y0 = [0, lam]  

sol = odeint(diffurSystem, y0, t, args=(lam,))
print(sol)
print(lam)

import matplotlib.pyplot as plt
plt.plot(t, sol[:, 0], 'b', label='x(t)')
plt.plot(t, sol[:, 1], 'g', label='z(t)')
plt.legend(loc='best')
plt.xlabel('t')
plt.grid()
plt.show()