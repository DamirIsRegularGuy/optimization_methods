import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import odeint
# начальные значения и x в 0 передается в массиве
# time - границы от 0 до пи/2

def ode_system(massive, time):
  x = massive[0]
  z = massive[1]
  dxdt = z
  dzdt = 99-pow(x,3)
  return [dxdt, dzdt]

y0 = [0, 0]
t = np.linspace(0, np.pi/2, 101)

sol = odeint(ode_system, y0, t)
print(sol)

plt.plot(t, sol[:, 0], 'b', label='x(t)')
plt.plot(t, sol[:, 1], 'g', label='z(t)')
plt.legend(loc='best')
plt.xlabel('t')
plt.grid()
plt.show()