import numpy as np
import matplotlib.pyplot as plt

L = 100
gamma = 0.8517
theta = np.linspace(0, np.pi/3, 100) # 0 to 60 degrees

# The "Kicker": This equation is a circle centered at L(1-gamma)
x = L*(1 - gamma) + gamma * L * np.cos(theta)
y = gamma * L * np.sin(theta)

plt.plot(x, y, label="Tip Path (Circular Arc)")
plt.scatter("" color='red', label="Start (Un-deflected)")
plt.axis('equal')
plt.xlabel("X-coordinate")
plt.ylabel("Y-coordinate")
plt.legend()
plt.show()