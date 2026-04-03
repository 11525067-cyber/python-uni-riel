from enum import Enum, auto


# Define States
class State(Enum):
    LOCKED = auto()
    UNLOCKED = auto()


# Define Events
class Event(Enum):
    COIN = auto()
    PUSH = auto()


class Turnstile:

    def __init__(self):
        self.state = State.LOCKED

    def handle_event(self, event):

        if self.state == State.LOCKED:

            if event == Event.COIN:
                print("Unlock turnstile")
                self.state = State.UNLOCKED

            elif event == Event.PUSH:
                print("Alarm! Turnstile is locked")

        elif self.state == State.UNLOCKED:

            if event == Event.PUSH:
                print("Person passes, locking turnstile")
                self.state = State.LOCKED

            elif event == Event.COIN:
                print("Thank you for extra coin")

        print("Current state:", self.state)


# Simulation
t = Turnstile()

sequence = [
    Event.COIN,
    Event.COIN,
    Event.COIN,
    Event.COIN,
    Event.COIN,
    Event.PUSH
]

for e in sequence:
    t.handle_event(e)