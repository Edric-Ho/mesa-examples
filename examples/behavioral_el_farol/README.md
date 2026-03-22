# Behavioral El Farol

This folder contains a behavioral implementation of the El Farol Bar problem. Agents decide whether to attend a bar with limited capacity based on past attendance, previous payoff, and a structured decision process.

The model keeps the core coordination problem of El Farol, but makes the agent decision stages explicit. Each agent:

- observes attendance history
- forms a simple belief about future attendance
- evaluates whether attending is desirable
- makes a probabilistic decision
- acts by attending or staying home

This version is intended as an example of how explicit behavioral structure can be introduced into a classic Mesa model without changing the core phenomenon.

## How to Run

You can explore the model and visualize attendance dynamics in the notebook:

- `behavioral_el_farol.ipynb`

You can test the model itself by running:

```bash
pytest tests.py
```

## Files

- `behavioral_el_farol/agents.py`: Agent definition and decision logic
- `behavioral_el_farol/model.py`: Model definition and simulation loop
- `behavioral_el_farol.ipynb`: Notebook for running and visualizing the model
- `tests.py`: Basic tests for model behavior

## Model Notes

Compared to a deterministic implementation, this model introduces:

- heterogeneous prediction windows across agents
- probabilistic decision-making
- explicit separation of decision stages

These additions reduce pathological synchronization and produce bounded fluctuations around capacity.
This example also illustrates how explicit decision structure can be integrated into agent-based models without increasing model complexity.
