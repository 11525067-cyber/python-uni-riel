class FuelTank:
    def __init__(self, capacity: float):
        self._level = 0.0
        self._capacity = capacity

    def fill(self, amount: float):
        if self._level + amount > self._capacity:
            print("Overflow prevented!")
        else:
            self._level += amount
            print("OK, current level:", self._level)

    def drain(self, amount: float) -> None:
        if amount > self._level:
            print("Cannot drain below 0!")
        else:
            self._level -= amount
            print("OK, current level:", self._level)


tank = FuelTank(50)

tank.fill(30)
tank.fill(25)
tank.drain(10)
tank.drain(30)