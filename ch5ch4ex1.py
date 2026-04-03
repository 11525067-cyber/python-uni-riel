from enum import Enum 

class State:
    RED = 0
    GREEN = 1
    YELLOW = 2

class Trafficlight:
    def __init__(self):
        self.State = State.RED
    def transition(self, event):
        if event == "TICK":
            if self.State == State.RED:
                print("YELLOW")
         