torques = [1.2, 5.5, 0.8, 10.2, 4.9, -2.1, 7.0]

safe_torques = [t for t in torques if abs(t) <= 5.0]
safe_torques.append(0.0)

print(safe_torques)


#Tuples
point = (10, 20)
color = (255, 128, 0)
single = (42,)
#Access
print(point[0])
print(color[1])
#Unpacking
x, y = point
r, g, b = color
print(f"Point: ({x},{y})")

#Dictionaries: Basics
config = {
    "sample_rate_hz" : 100,
    "max_voltage": 12.0,
    "port" : "COM3",
}
print(config["sample_rate_hz"])
print(config["port"])
if "port" in config:
    print("Port is configured")
baudrate = config.get("baudrate", 9600)

#Dictionaries medium
config = {"name": "Motor", "speed": 100}
config["speed"] = 200
config["direction"] = "forward" 
del config["name"]
for key, value in config.items