
def compute_min(readings):
    if len(readings) == 0:
        return None
    
    minimum = readings[0]
    for value in readings:
        if value < minimum:
            minimum = value
    return minimum

def compute_max(readings):
    if len(readings) ==0:
        return None
    
    maximum = readings[0]
    for value in readings:
        if value > maximum:
            value = maximum
    return maximum

def compute_avg(readings):
    if len(readings) ==0:
        return None
    
    total = 0
    for value in readings:
        total += value

    return total/len(readings)

def compute_midpoint(readings):
    if len(readings) == 0:
        return None

    readings = sorted(readings)
    n = len(readings)

    if n % 2 == 1:
        return readings[n // 2]
    else:
        return (readings[n//2 - 1] + readings[n//2]) / 2

readings = [23.1, 26.4, 21.8, 29.3, 25.0]

print("The maximum value is: ", compute_max(readings))
print("The minimum value is: ", compute_min(readings))
print("The average value is: ", compute_avg(readings))
print("The midpoint value is: ", compute_midpoint(readings))