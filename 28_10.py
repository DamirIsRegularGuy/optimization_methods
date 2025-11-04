import numpy as np
from scipy.integrate import odeint

lambda1 = 1

def system(y, t):
    x1, x2, x3, p1, p2, p3 = y
    dx1dt = x2
    dx2dt = x3
    dx3dt = p3
    dp1dt = 0
    dp2dt = -p1
    dp3dt = -p2
    return [dx1dt, dx2dt, dx3dt, dp1dt, dp2dt, dp3dt]

y0 = [0., 0, 0, 0, -24, 0]
t = np.linspace(0, 1, 100)

sol = odeint(system, y0, t)

import matplotlib.pyplot as plt
plt.plot(t, sol[:, 0],  label='x1(t)')
plt.plot(t, sol[:, 1],  label='x2(t)')
plt.plot(t, sol[:, 2],  label='x3(t)')
plt.plot(t, sol[:, 3],  label='p1(t)')
plt.plot(t, sol[:, 4],  label='p2(t)')
plt.plot(t, sol[:, 5],  label='p3(t)')
plt.legend(loc='best')
plt.xlabel('t')
plt.grid()
plt.show()