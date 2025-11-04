import numpy as np


N = 100
a, b = 0, np.pi/2
h = (b - a) / N
x = np.linspace(a, b, N+1)

A = np.zeros((N - 1, N - 1))
f = np.sin(x)
Ai = 1/h**2 - 1/(2*h)
Bi = -2/h**2
Ci = 1/h**2 + 1/(2*h)

for i in range(N - 1):
    if i > 0:
        A[i, i - 1] = Ai
    A[i, i] = Bi
    if i < N - 2:
        A[i, i + 1] = Ci

f[0] = f[0] - Ai*1
f[N-2] = f[N-2] - Ci*1
res = np.linalg.solve(A, f[0:N-1])
print(res)
res = np.concatenate(([1], res, [1]))

import matplotlib.pyplot as plt
plt.plot(x, res)
plt.xlabel('x')
plt.ylabel('u(x)')
plt.legend()
plt.grid(True)
plt.show()


