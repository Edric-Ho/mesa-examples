from behavioral_el_farol.model import ElFarolModel


def test_attendance_and_payoff_consistency():
    model = ElFarolModel(n_agents=30, capacity=15, seed=42)
    model.step()

    intended_attendees = sum(agent.going for agent in model.agents)
    assert model.current_attendance == intended_attendees

    for agent in model.agents:
        if agent.going:
            if model.current_attendance <= model.capacity:
                assert agent.last_payoff == 1
            else:
                assert agent.last_payoff == -1
        else:
            assert agent.last_payoff == 0


def test_attendance_bounds_always_valid():
    model = ElFarolModel(n_agents=30, capacity=15, seed=42)

    for _ in range(10):
        model.step()
        assert 0 <= model.current_attendance <= 30
