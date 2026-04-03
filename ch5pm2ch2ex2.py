readings = [0.1, 0.3, 15.7, 0.2, 0.4, 18.2, 0.3]

clean = [a for a in readings if abs(a) <= 2.0]

mean = sum(clean)/len(clean)
print("Clean: ", clean)
print("Mean:", mean)