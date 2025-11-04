import numpy as np
from scipy.integrate import odeint

lambda1 = 15 #39.47841760435743

def system(y, t, alpha):
    x1, x2, p1, p2, Y = y
    dx1dt = x2
    dx2dt = p2 * (1 + alpha * t**4)
    dp1dt = lambda1
    dp2dt = -p1
    dYdt = x1
    return [dx1dt, dx2dt, dp1dt, dp2dt, dYdt]

alpha = [0., 0.01, 1., 10.]

# -14.200005
y0 = [0., 1., -15, -6.00011, 0.]
t = np.linspace(0, 1, 100)

sol = odeint(system, y0, t, args=(0.01,))

import matplotlib.pyplot as plt
plt.plot(t, sol[:, 0],  label='x1(t)')
plt.plot(t, sol[:, 1],  label='x2(t)')
plt.plot(t, sol[:, 2],  label='p1(t)')
plt.plot(t, sol[:, 3],  label='p2(t)')
plt.plot(t, sol[:, 4],  label='y(t)')
plt.legend(loc='best')
plt.xlabel('t')
plt.grid()
plt.show()
