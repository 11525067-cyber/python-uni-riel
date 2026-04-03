text = "Hello world"
#String methods and Formatting
print(text.strip())
print(text.upper())
print(text.lower())
print(text.replace("world","python"))
print(text.split())

name = "Alice"
age = 30 
print(f"Name: {name}, Age: {age}")
print(f"Temperature: {25.5:.1f} degrees Celcius")
print("Name: {}, Age: {}".format(name,age))

#Creationandaccess
readings = [0.1,0.2,0.3]
mixed = [1, "hello", 3.14, True]
empty = []
print (readings[0])
print (mixed[-1])
print (readings[0:2])
print (readings[1:])
print (len(readings))
print (len(mixed))

#List comprehension
# Traditional way
squares = []
for i in range(5):
    squares.append(i ** 2)
print(squares)  # [0, 1, 4, 9, 16]

# List comprehension (preferred)
squares = [i ** 2 for i in range(5)]
print(squares)  # [0, 1, 4, 9, 16]

# With condition
even_squares = [i ** 2 for i in range(10) if i % 2 == 0]
print(even_squares)  # [0, 4, 16, 36, 64]

# Real-world example: sensor data filtering
readings = [0.1, 0.5, 2.3, 0.2, 1.1]
valid = [r for r in readings if r < 2.0]
print(valid)  # [0.1, 0.5, 0.2, 1.1]
