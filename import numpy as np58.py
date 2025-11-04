import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt
from ipywidgets import interact, FloatSlider

def system(state, t, alpha):
    v, y = state
    dydn = -1 / (v * alpha * y**(1/2))
    dydnn = 4/3 * t / (2 * v * alpha * y**2)
    return [dydn, dydnn]

# функция для решения и построения
def solve_and_plot(alpha):
    y0 = [1.0, 1.30]
    t = np.linspace(0, 1, 200)
    sol = odeint(system, y0, t, args=(alpha,))

    plt.figure(figsize=(7,4))
    plt.plot(t, sol[:, 0], label='y(t)')
    plt.plot(t, sol[:, 1], label="dy/dn(t)")
    plt.title(f'alpha = {alpha:.3f}')
    plt.xlabel('t')
    plt.grid(True)
    plt.legend()
    plt.show()

# интерактивный ползунок
interact(solve_and_plot, alpha=FloatSlider(value=1.0, min=-5, max=10, step=0.5))
