def linear_interpolate(x0: float, y0: float, x1: float, y1: float, x: float) -> float:
    
    if x1 == x0:
        raise ValueError("x0 and x1 must be different")
    return y0 + (x - x0) * (y1 - y0)/(x1 - x0)
measure_voltage = 2.432342323
temp = linear_interpolate(0.0, 0.0, 3.0, 90.0, measure_voltage)
print(f"{temp:.3f} degrees Celcius")