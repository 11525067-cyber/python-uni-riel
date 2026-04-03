class ConveyorBelt:
    def __init__(self, speed_rpm: int):
        self.speed_rpm = speed_rpm


class LinearBelt(ConveyorBelt):
    def __init__(self, speed_rpm: int):
        super().__init__(speed_rpm)

    def run(self):
        print(f"LinearBelt running at {self.speed_rpm} RPM")


class SortingBelt(ConveyorBelt):
    def __init__(self, speed_rpm: int):
        super().__init__(speed_rpm)

    def run(self):
        print(f"SortingBelt running at {self.speed_rpm} RPM")

    def sort_item(self):
        print("Sorting item by weight...")


belt = LinearBelt(speed_rpm=30)
sorter = SortingBelt(speed_rpm=20)

belt.run()
sorter.run()
sorter.sort_item()
print(sorter.speed_rpm)