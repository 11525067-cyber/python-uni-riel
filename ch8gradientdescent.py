import numpy as np
import matplotlib.pyplot as plt

# Function and gradient
def f(x):
    return x**2 + 5

def grad(x):
    return 2*x

# Parameters (from pseudocode)
alpha = 0.1        # learning rate
epsilon = 1e-6     # convergence threshold
max_iter = 50

# Initialize parameter (start point)
x = 10
history = [x]

# Gradient Descent loop
for i in range(max_iter):
    gradient = grad(x)
    x_new = x - alpha * gradient
    
    history.append(x_new)
    
    # Convergence check
    if abs(x_new - x) < epsilon:
        break
    
    x = x_new

print("Minimum reached at x =", x)

# --------- Plot like your slide ---------
x_vals = np.linspace(-12, 12, 400)
y_vals = f(x_vals)

plt.figure(figsize=(8,5))
plt.plot(x_vals, y_vals, label="f(x) = x^2 + 5")

# Gradient descent path
gd_x = np.array(history)
gd_y = f(gd_x)
plt.plot(gd_x, gd_y, 'o-', label="Gradient Descent Path")

# Start and minimum markers
plt.scatter(history[0], f(history[0]), s=100, label="Start")
plt.scatter(x, f(x), s=150, marker="*", label="Minimum Reached")

plt.xlabel("x (Parameter)")
plt.ylabel("f(x) (Loss)")
plt.title("1D Gradient Descent Visualization")
plt.legend()
plt.grid(True)
plt.show()