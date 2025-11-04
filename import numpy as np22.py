import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt

n = 2
nu = 1
a = 20

def system(state, t, A=a):
    y, dydeta = state
    dydeta2 = (2 * t) / ((n + 1) * nu * A * (y ** (1/n)))
    return [dydeta, dydeta2]


t = np.linspace(0, 1, 100)

y0 = 1.0
dydeta0 = -1 / (nu * a * y0 ** (1/n))
state0 = [nu, dydeta0]

sol = odeint(system, state0, t)

plt.plot(t, sol[:, 0], label='y(n)')
plt.plot(t, sol[:, 1], label="y'(n)")
plt.xlabel('n')
plt.ylabel('Значения')
plt.legend()
plt.grid()
plt.show()
