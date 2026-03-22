import mesa
from mesa.datacollection import DataCollector
from .agents import BarCustomer


class ElFarolModel(mesa.Model):
    def __init__(self, n_agents: int = 100, capacity: int = 60, seed=None) -> None:
        super().__init__(rng=seed)

        self.n_agents = n_agents
        self.capacity = capacity
        self.current_attendance = 0
        self.attendance_history: list[int] = []

        for _ in range(n_agents):
            BarCustomer(self)

        self.datacollector = DataCollector(
            model_reporters={
                "Attendance": lambda m: m.current_attendance,
                "Overcrowded": lambda m: int(m.current_attendance > m.capacity),
            }
        )

    def step(self) -> None:
        self.agents.do("step")

        attendees = [agent for agent in self.agents if agent.going]
        self.current_attendance = len(attendees)

        for agent in self.agents:
            agent.finalize_round(self.current_attendance)

        self.attendance_history.append(self.current_attendance)
        self.datacollector.collect(self)
