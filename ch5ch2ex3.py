import matplotlib.pyplot as plt

T = 80.0
T_env = 20.0
k = 0.1
dt = 1.0
t = 0.0

time = []
temp = []

while T > 21.0:
    T = T + (-k * (T - T_env)) * dt
    t += dt

    time.append(t)
    temp.append(T)

    print(f"t={t:.1f}s  T={T:.2f}°C")

plt.plot(time, temp, marker='o')   # dots on each step
plt.xlabel("Time (s)")
plt.ylabel("Temperature (°C)")
plt.title("Cooling Simulation")
plt.grid()
plt.show()