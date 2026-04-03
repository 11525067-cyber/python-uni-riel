state = "SAFE"

while True:
    inp = input("Enter input (E, D, S) or Q to quit: ")

    if inp == "Q":
        break

    if state == "SAFE":
        if inp == "E":
            state = "E_OK"
        else:
            state = "SAFE"

    elif state == "E_OK":
        if inp == "D":
            state = "READY"
        elif inp == "E":
            state = "E_OK"
        else:
            state = "SAFE"

    elif state == "READY":
        if inp == "S":
            state = "MOTOR_ON"
        else:
            state = "SAFE"

    elif state == "MOTOR_ON":
        print("MOTOR IS FUCKING RUNNING STOP CLOSING THE DOOR")
        state = "SAFE"

    print("Current state:", state)