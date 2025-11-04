import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt

def system(state, t, alpha):
    v, y = state
    dydn = -1/(v*alpha*y**(1/2))
    dydnn = 4/3*t/(2*v*alpha*y**2)

    return [dydn, dydnn]

y0 = [1.0, 1.3] #1.30]
t = np.linspace(0, 1, 100)

alpha_values = [-5, -1, 1, 5, 10]
sol = odeint(system, y0, t, args=(1.7156,))  #1.7156

import matplotlib.pyplot as plt
plt.plot(t, sol[:, 0],  label='y(t)')
plt.plot(t, sol[:, 1],  label='dydn(t)')
plt.legend(loc='best')
plt.xlabel('t')
plt.grid()
plt.show()
