# Smart Traffic Control with Game Theory

Two neighbouring intersections, **A** and **B**, share an east-west road. Each has an intelligent signal agent that picks one action per round:

| Action | Effect |
|---|---|
| `EW_GREEN` | Clears up to 14 cars if the neighbour is also `EW_GREEN` (green wave), otherwise up to 6 |
| `NS_GREEN` | Clears up to 10 cars |
| `HOLD_RED` | Clears 0 cars |

An agent's payoff is the number of cars it clears. The best choice depends on the other signal, which makes this a game. A new payoff matrix is built from the queues each round.

## Setup

```
python -m venv .venv
.venv\Scripts\activate          (Windows)
source .venv/bin/activate       (Mac / Linux)
pip install -r requirements.txt
python main.py
python -m pytest tests/test_core.py
```

If those run, you are ready. See `TASKS.md` for your part.

## Working on your part

1. Open only your own file in `src/` and replace each `raise NotImplementedError` with code.
2. Check it: `python -m pytest tests/test_member3.py` (use your number). Failures are expected until you finish.
3. Do not change `game.py`, `environment.py`, `agents.py` or `simulation.py` without telling everyone.

When all six parts pass, `python run_all.py` creates every table and chart in `results/`.

## Structure

| File | Owner |
|---|---|
| `src/game.py`, `environment.py`, `agents.py`, `simulation.py`, `main.py`, `run_all.py` | Shared, already working |
| `src/experiments.py`, `run_member1.py` | Member 1 (done) |
| `src/dominance.py` | Member 2 |
| `src/pure_equilibrium.py` | Member 3 |
| `src/mixed_equilibrium.py` | Member 4 |
| `src/belief_learning.py` | Member 5 |
| `src/sequential_game.py`, `src/charts.py` | Member 6 |
| `report/report_outline.md` | Everyone |
