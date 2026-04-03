raw = "   [WARN] MotorTemp:87.3   "

raw = raw.strip()

level_part, value_part = raw.split()

level = level_part.replace("[", "").replace("]", "")

value = float(value_part.split(":")[1])

print(f"Level: {level} | Value: {value:.2f} °C")