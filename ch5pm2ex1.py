from abc import ABC, abstractmethod
class Drone(ABC):
    def __init__(self, name): self.name = name
    @abstractmethod
    def launch(self) -> None: pass

class FixedWing(Drone):
    def launch(self) -> None: print(f'FixedWing "{self.name}" taking off on runway.')

class Quadrotor(Drone):
    def launch(self) -> None: print(f'Quadrotor "{self.name}" spinning up 4 rotors.')

fleet = [FixedWing("Eagle"), Quadrotor("Hawk")]
for d in fleet: d.launch()