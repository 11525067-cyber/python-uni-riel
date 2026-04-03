import mujoco
from simulation import Simulation

MODEL_PATH = "mujoco_menagerie/anybotics_anymal_b/scene.xml"

def main():
    sim = Simulation(model_path=MODEL_PATH)

    def step_callback():
        mujoco.mj_step(sim._model, sim._data)
        sim._time += sim.timestep

    sim.run(duration=100.0, step_callback=step_callback, viewer=True)


if __name__ == "__main__":
    main()