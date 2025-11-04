import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation


t = np.linspace(0, 2 * np.pi, 400)
x = 16 * np.sin(t) ** 3
y = 13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t)

x = x / 18.0
y = y / 18.0


fig, ax = plt.subplots(figsize=(6, 6))
ax.set_aspect('equal')
ax.axis('off')


line, = ax.plot(x, y, color='red', linewidth=2)
fill = ax.fill_between(x, y, -2, color='red', alpha=0.6)

text = ax.text(0, 0, "Амира ван лав", color='white',
               fontsize=18, fontweight='bold',
               ha='center', va='center')


pulse_strength = 0.12   # амплитуда "биения"
pulse_freq = 2          # сколько пульсов за цикл
frames = 120            # число кадров

def update(frame):
   
    scale = 1.0 + pulse_strength * np.sin(2 * np.pi * pulse_freq * frame / frames)
    xs = x * scale
    ys = y * scale

 
    line.set_data(xs, ys)

  
    for coll in ax.collections:
        coll.remove()
    ax.fill_between(xs, ys, -2, color='red', alpha=0.6)

    return (line,)

anim = FuncAnimation(fig, update, frames=frames, interval=30, blit=True)

anim.save("heart.gif", writer='pillow', fps=30)
print("✅ Гифка сохранена как 'heart.gif'!")

plt.show()
