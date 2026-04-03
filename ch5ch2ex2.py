v, dt, g = 1.0, 0.1, -9.81 # Initial velocity, time step, gravity
t = 0.0
t_end = 3.6

while t <= t_end :
    print(f"t = {t:.2f}s  v = {v:.2f}m/s")
    v = v + g * dt
    t += dt
