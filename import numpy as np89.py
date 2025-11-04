import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider

n0 = 1.5
v0 = 0.576
a0 = 1.243
alpha0 = 2.0
eps = 1e-8
y0=2.0

def system(state, t, n, v, alpha):
    dydn, y = state
    dydnn = (t**(2*n/(n+1))*y - (t**2-1)*dydn)/(v*n*alpha**((1-2*n)/n)*y**((n+1)/n))
    return [dydn, dydnn]

def solve_system(n, v, alpha, y):
    dydn0 = -alpha**((2*n - 1)/n)/(v*y**(1/n))
    y0 = [dydn0, y]
    t = np.linspace(0, 1, 300)
    sol = odeint(system, y0, t, args=(n, v, alpha))
    return t, sol[:, 1], sol[:, 0] 

t, y, dydn = solve_system(n0, v0, alpha0, y0)

fig, ax = plt.subplots()
plt.subplots_adjust(bottom=0.35)
(line1,) = ax.plot(t, y, label="y(t)", lw=2)
(line2,) = ax.plot(t, dydn, label="y'(t)", lw=2)
ax.legend()
ax.set_xlabel("t")
ax.set_ylabel("y, y'")
ax.grid(True)

axcolor = 'lightgoldenrodyellow'
ax_y = plt.axes([0.1, 0.25, 0.65, 0.03], facecolor=axcolor)
ax_n = plt.axes([0.1, 0.20, 0.65, 0.03], facecolor=axcolor)
ax_v = plt.axes([0.1, 0.15, 0.65, 0.03], facecolor=axcolor)
ax_alpha = plt.axes([0.1, 0.10, 0.65, 0.03], facecolor=axcolor)

s_y = Slider(ax_y, 'y', 0.1, 5.0, valinit=a0, valstep=0.01)
s_n = Slider(ax_n, 'n', 0.5, 5.0, valinit=n0, valstep=0.01)
s_v = Slider(ax_v, 'v', 0.1, 5.0, valinit=v0, valstep=0.01)
s_alpha = Slider(ax_alpha, 'α', 0.1, 5.0, valinit=alpha0, valstep=0.01)

def update(val):
    n = s_n.val
    v = s_v.val
    alpha = s_alpha.val
    y_init = s_y.val
    t, y, dydn = solve_system(n, v, alpha, y_init)
    line1.set_ydata(y)
    line2.set_ydata(dydn)
    line1.set_xdata(t)
    line2.set_xdata(t)
    ax.relim()
    ax.autoscale_view()
    fig.canvas.draw_idle()

for s in [s_y, s_n, s_v, s_alpha]:
    s.on_changed(update)

plt.show()

