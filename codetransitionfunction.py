from enum import Enum

class State(Enum):
    RELEASED = 0
    PRESSED = 1
    VALID_PRESS = 2


# q0 - Released, waiting for press
# q1 - Button currently pressed
# q2 - Complete press cycle detected

class ButtonPress:

    def __init__(self) -> None:
        self._state = State.RELEASED  # initial state

    def reset(self) -> None:
        """Reset automaton to initial state."""
        self._state = State.RELEASED


    def transition(self, symbol: str) -> None:
        if symbol not in {"R", "P"}:
            raise ValueError("Alphabet must be {'R', 'P'}")

        if self._state == State.RELEASED:
            if symbol == "R":
                self._state = State.RELEASED
            elif symbol == "P":
                self._state = State.PRESSED

        elif self._state == State.PRESSED:
            if symbol == "P":
                self._state = State.PRESSED
            elif symbol == "R":
                self._state = State.VALID_PRESS

        elif self._state == State.VALID_PRESS:
            if symbol == "R":
                self._state = State.RELEASED
            elif symbol == "P":
                self._state = State.PRESSED


    def is_accepting(self) -> bool:
        """Check if current state is accepting."""
        return self._state == State.VALID_PRESS


    def run(self, input_sequence: list[str]) -> bool:
        """
        Process a sequence of symbols and return True
        if a valid press cycle is detected at the end.
        """
        self.reset()

        for symbol in input_sequence:
            self.transition(symbol)

        return self.is_accepting()


dfa = ButtonPress()

test_sequences = [
    ["R", "P", "R"],
    ["P", "R"],
    ["R", "R", "R"],
    ["R", "P", "P"],
    ["R", "P", "P", "R"],
    ["P", "P", "R", "R"]
]

for seq in test_sequences:
    result = dfa.run(seq)
    print(f"{seq} -> {'VALID PRESS' if result else 'NOT VALID'}")