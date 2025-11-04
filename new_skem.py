import numpy as np


N = 310
a, b = 1, np.pi/2
h = (b - a) / N
u0 = 3
uN = 3
x = np.linspace(a, b, N+1)

Ai = 1/h**2 + 1/(2*h)
Bi = -2/h**2
Ci = 1/h**2 - 1/(2*h)

A = np.zeros((N - 1, N - 1))
f = np.log(x)



for i in range(N - 1):
    if i > 0:
        A[i, i - 1] = Ai
    A[i, i] = Bi
    if i < N - 2:
        A[i, i + 1] = Ci

f[0] = f[0] - Ai*u0
f[N-2] = f[N-2] - Ci*uN
res = np.linalg.solve(A, f[0:N-1])
print(res)
res = np.concatenate(([u0], res, [uN]))

import matplotlib.pyplot as plt
plt.plot(x, res)
plt.xlabel('x')
plt.ylabel('u(x)')
plt.legend()
plt.grid(True)
plt.show()