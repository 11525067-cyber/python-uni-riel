state = "IDLE"

seq = input("Enter sequence: ").split()

for s in seq:

    if state == "IDLE":
        if s == "L": state = "FILLING"
        elif s == "H": state = "ERROR"

    elif state == "FILLING":
        if s == "H": state = "FULL"

    elif state == "FULL":
        if s == "L": state = "FILLING"

    elif state == "ERROR":
        if s == "R": state = "IDLE"

print("Final State:", state)