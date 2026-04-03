import math

class JointAngle:
    def __init__(self):
        self._degrees = 0.0

    def set_degrees(self, value):
        if not (-180 <= value <= 180):
            raise ValueError("out of range [-180, 180]")
        self._degrees = value

    @property
    def degrees(self) -> float:
        return self._degrees

    @property
    def radians(self) -> float:
        return math.radians(self._degrees)


j = JointAngle()
try:
    j.set_degrees(270)

except ValueError as e:
    print(e)
