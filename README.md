# Smart Traffic Control with Game Theory

Two neighbouring intersections, **A** and **B**, share an east-west road. Each has an intelligent signal agent. This project models their decisions as a game and compares seven ways of playing it, from simple timers to equilibrium and learning strategies, in a traffic simulation.

The full write-up is in `Smart Traffic Control Final Report.pdf`.

## Contents

1. [The game](#the-game)
2. [The traffic simulation](#the-traffic-simulation)
3. [The seven agents](#the-seven-agents)
4. [Worked examples](#worked-examples)
5. [Setup](#setup)
6. [Running the project](#running-the-project)
7. [Results and performance measures](#results-and-performance-measures)
8. [Animated window](#animated-window)
9. [Tests](#tests)
10. [Project structure](#project-structure)

## The game

Each round, each signal picks one action:

| Action | Effect |
|---|---|
| `EW_GREEN` | Clears up to 14 cars if the neighbour is also `EW_GREEN` (green wave), otherwise up to 6 |
| `NS_GREEN` | Clears up to 10 cars |
| `HOLD_RED` | Clears 0 cars |

The number of cars cleared is the player's **payoff**. Capacities are capped by the cars actually waiting, so `EW_GREEN` clears `min(east-west queue, 14 or 6)` and `NS_GREEN` clears `min(north-south queue, 10)`.

The best choice depends on what the neighbour does, so this is a two-player game. The **normal form** is a 3x3 table (A's action in rows, B's in columns) holding both payoffs. A new payoff matrix is built from the current queues every round (`build_game` in `src/game.py`).

## The traffic simulation

- Each intersection holds an east-west queue and a north-south queue. Both start at 8 cars.
- Every round both agents choose an action, cars are cleared, then new cars arrive.
- Arrivals are Poisson random numbers. Normal demand averages **6** east-west and **4** north-south cars per round.
- **Rush hour** raises east-west arrivals to **8** per round during rounds 70 to 129.
- A simulation lasts 200 rounds. A random seed makes each run repeatable.
- Both intersections use the same type of agent in a given run.

## The seven agents

All agents inherit from `TrafficAgent` (`src/agents.py`). They implement `choose_action(game, own_queues)`. Learning agents also use `observe(opponent_action)`, which is called after each round.

| Agent | Game theory idea | How it plays | File |
|---|---|---|---|
| `fixed_time` | Baseline | A timer: both signals alternate `EW_GREEN` and `NS_GREEN` every round. | `src/agents.py` |
| `longest_queue` | Baseline | Serves its own longer queue. Ignores the other signal. | `src/agents.py` |
| `dominance` | Strict dominance, iterated elimination | Removes strictly dominated actions for both players until none remain. Then picks the remaining action with the best worst case. | `src/dominance.py` |
| `pure_nash` | Best response, pure Nash equilibrium | Finds every pure equilibrium and plays its part of the one with the highest total cars cleared. Falls back to longest queue if none exists. | `src/pure_equilibrium.py` |
| `mixed_nash` | Mixed strategies, indifference method | Plays a random mix of `EW_GREEN` and `NS_GREEN` that makes the other signal indifferent. Falls back to longest queue if no valid mix exists. | `src/mixed_equilibrium.py` |
| `belief_learning` | Beliefs, fictitious play | Counts the neighbour's past actions (starting from one imagined observation of each), turns them into probabilities, and best-responds to that belief. | `src/belief_learning.py` |
| `sequential` | Extensive form, backward induction | Assumes A moves first and B sees it. Solves B's reply for each A action, then picks A's best. Each signal plays its part of that path. | `src/sequential_game.py` |

Ties in best-response and dominance logic go to the lowest action number (`EW_GREEN`, then `NS_GREEN`, then `HOLD_RED`).

## Worked examples

Two example games in `src/game.py` show the solution concepts.

**`balanced_game()`** (A: 14 east-west, 10 north-south. B: 14 east-west, 8 north-south)

- Iterated elimination removes `HOLD_RED` for both signals, leaving `EW_GREEN` and `NS_GREEN`.
- Two pure Nash equilibria: (`EW_GREEN`, `EW_GREEN`) and (`NS_GREEN`, `NS_GREEN`).
- One mixed Nash equilibrium: A plays `EW_GREEN` with probability 0.25 and `NS_GREEN` with 0.75. B plays each with 0.5.
- Backward induction, with A moving first, gives (`EW_GREEN`, `EW_GREEN`).

**`north_south_rush_game()`** (A: 14 east-west, 10 north-south. B: 8 east-west, 10 north-south)

- Iterated elimination leaves only `NS_GREEN` for both signals, so the game is solved by dominance.
- The single pure Nash equilibrium is (`NS_GREEN`, `NS_GREEN`).
- There is no valid mixed equilibrium.

## Setup

Python 3 is required.

```
python -m venv .venv
.venv\Scripts\activate          (Windows)
source .venv/bin/activate       (Mac / Linux)
pip install -r requirements.txt
```

`requirements.txt` installs `numpy`, `pandas`, `matplotlib` and `pytest`. The animated window also needs `pygame` (see [Animated window](#animated-window)).

## Running the project

| Command | What it does |
|---|---|
| `python main.py` | Quick demo. Prints the payoff matrices of the balanced game, compares the two baseline agents over 200 rounds, and writes `results/baseline_results.csv`. |
| `python run_all.py` | Full experiment. Runs all seven agents on constant and rush-hour demand, with 20 seeds each, and writes every table and chart to `results/`. |
| `python GUI/pygame_window.py` | Live animated window. |
| `python -m pytest` | Runs all the tests. |

Run these from the project folder.

## Results and performance measures

`python run_all.py` creates these files in `results/`:

| File | Contents |
|---|---|
| `payoff_table.csv` | The 3x3 normal form of the balanced game, as "(A's payoff, B's payoff)" |
| `all_runs.csv` | One row per run (agent, demand profile, seed and the four measures) |
| `summary.csv` | The four measures averaged over seeds, per demand profile and agent. Also printed to the screen. |
| `agent_comparison.png` | Bar chart of average cars waiting per agent, for each demand profile |
| `queue_over_time.png` | Line chart of cars waiting by round for each agent, under rush hour (seed 1) |

Each run is scored on four measures:

| Measure | Meaning |
|---|---|
| `average_cars_cleared` | Mean cars cleared per round by both intersections together. Higher is better. |
| `average_cars_waiting` | Mean cars waiting across both intersections. Lower is better. |
| `maximum_cars_waiting` | The largest number of cars waiting in any round. Lower is better. |
| `coordination_rate` | Share of rounds in which both signals chose the same action. |

## Animated window

The Pygame window in `GUI/` plays the simulation round by round using the real code in `src/`, so its numbers match the experiments. It shows the roads, lights and cars, the payoff matrix (a dot marks a pure Nash equilibrium and a box marks what the two signals chose), and a chart.

```
pip install pygame
python GUI/pygame_window.py
```

| Key | Action |
|---|---|
| Space | Play or pause |
| Right | Play one round |
| 1 to 7 | Choose the agent (restarts from round 1) |
| H | Turn rush hour on or off |
| Up / Down | Faster or slower |
| R | Restart |
| Esc | Close |

The buttons at the bottom of the window do the same things with the mouse. See `GUI/README.md` for details.

## Tests

```
python -m pytest
```

To run one file, for example `python -m pytest tests/test_member3.py`.

| Test file | Covers |
|---|---|
| `tests/test_core.py` | Game model, environment, baseline agents and simulation |
| `tests/test_member1.py` | Payoff table, rush-hour demand and the experiment runner |
| `tests/test_member2.py` | Dominance and iterated elimination |
| `tests/test_member3.py` | Best response and pure Nash equilibrium |
| `tests/test_member4.py` | Mixed strategies and mixed Nash equilibrium |
| `tests/test_member5.py` | Beliefs and learning |
| `tests/test_member6.py` | Extensive form and backward induction |

## Project structure

```
main.py                  quick baseline demo
run_all.py               full experiment: all agents, tables and charts
conftest.py              pytest configuration
requirements.txt         Python dependencies
src/
  game.py                actions, payoffs, build_game, worked examples
  environment.py         queues, Poisson arrivals, demand
  agents.py              TrafficAgent interface and the two baselines
  simulation.py          run_simulation and summarise_simulation
  experiments.py         payoff table, rush-hour demand, run_experiments
  dominance.py           iterated elimination and DominanceAgent
  pure_equilibrium.py    best response, pure Nash and PureNashAgent
  mixed_equilibrium.py   mixed Nash and MixedNashAgent
  belief_learning.py     beliefs, fictitious play and BeliefLearningAgent
  sequential_game.py     backward induction and SequentialAgent
  charts.py              the two result charts
GUI/                     Pygame animated window (own README)
tests/                   pytest tests
results/                 generated tables and charts
```
