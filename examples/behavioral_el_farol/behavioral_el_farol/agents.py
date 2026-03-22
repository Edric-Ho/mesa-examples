import math
import mesa


class MovingAveragePredictor:
    def __init__(self, window: int = 5):
        self.window = window

    def predict(self, attendance_history: list[int]) -> float:
        if not attendance_history:
            return 0.0
        recent = attendance_history[-self.window :]
        return sum(recent) / len(recent)


class DecisionPipeline:
    def run(self, agent: "BarCustomer") -> None:
        observation = self.observe(agent)
        belief = self.update_belief(agent, observation)
        evaluation = self.evaluate(agent, belief)
        decision = self.decide(agent, evaluation)
        self.act(agent, decision)

    def observe(self, agent: "BarCustomer") -> dict:
        return {
            "attendance_history": list(agent.model.attendance_history),
            "capacity": agent.model.capacity,
            "last_payoff": agent.last_payoff,
        }

    def update_belief(self, agent: "BarCustomer", observation: dict) -> dict:
        prediction = agent.predictor.predict(observation["attendance_history"])
        agent.predicted_attendance = prediction
        return {"predicted_attendance": prediction}

    def evaluate(self, agent: "BarCustomer", belief: dict) -> dict:
        predicted = belief["predicted_attendance"]
        capacity = agent.model.capacity
        go_value = capacity - predicted
        stay_value = 0
        return {"go_value": go_value, "stay_value": stay_value}

    def decide(self, agent: "BarCustomer", evaluation: dict) -> str:
        diff = evaluation["go_value"] - evaluation["stay_value"]
        p_go = 1 / (1 + math.exp(-0.15 * diff))
        return "go" if agent.random.random() < p_go else "stay"

    def act(self, agent: "BarCustomer", decision: str) -> None:
        agent.going = decision == "go"


class BarCustomer(mesa.Agent):
    def __init__(self, model: "ElFarolModel", predictor=None) -> None:
        super().__init__(model)

        if predictor is None:
            window = self.random.choice([3, 5, 8, 12])
            self.predictor = MovingAveragePredictor(window=window)
        else:
            self.predictor = predictor

        self.pipeline = DecisionPipeline()
        self.predicted_attendance = 0.0
        self.going = False
        self.last_payoff = 0
        self.total_payoff = 0

    def step(self) -> None:
        self.pipeline.run(self)

    def finalize_round(self, realized_attendance: int) -> None:
        if self.going:
            self.last_payoff = 1 if realized_attendance <= self.model.capacity else -1
        else:
            self.last_payoff = 0

        self.total_payoff += self.last_payoff
