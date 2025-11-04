import numpy as np
from scipy.integrate import odeint, simpson

lambda1 = 22.5

def system(y, t):
    x1, p1 = y
    dx1dt = p1
    dp1dt = 24*t**2+lambda1*t
    return [dx1dt, dp1dt]


y0 = [1.0, -1.75]
t = np.linspace(0, 1, 100)

sol = odeint(system, y0, t)

I = simpson(t*sol[:, 0], t)
print("x1(t) =", I)

import matplotlib.pyplot as plt
plt.plot(t, sol[:, 0],  label='x1(t)')
plt.plot(t, sol[:, 1],  label='p1(t)')
plt.legend(loc='best')
plt.xlabel('t')
plt.grid()
plt.show()