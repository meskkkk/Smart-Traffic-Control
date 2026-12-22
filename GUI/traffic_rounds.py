"""Runs the project's simulation one round at a time, so the window can show it.

The order of steps is the same as in src/simulation.py, so the numbers match.
"""
import sys
from dataclasses import dataclass
from pathlib import Path

PROJECT_FOLDER = Path(__file__).resolve().parent.parent
if str(PROJECT_FOLDER) not in sys.path:
    sys.path.insert(0, str(PROJECT_FOLDER))

from src.agents import FixedTimeAgent, LongestQueueAgent
from src.belief_learning import BeliefLearningAgent
from src.dominance import DominanceAgent
from src.environment import NORMAL_RATES, TrafficEnvironment
from src.experiments import RUSH_HOUR_RATES
from src.game import (EW_GREEN, INTERSECTION_A, INTERSECTION_B, Queues, balanced_game,
                      build_game)
from src.mixed_equilibrium import MixedNashAgent
from src.pure_equilibrium import PureNashAgent
from src.sequential_game import SequentialAgent

ALL_AGENTS = [
    ("Fixed time", FixedTimeAgent),
    ("Longest queue", LongestQueueAgent),
    ("Dominance", DominanceAgent),
    ("Pure Nash", PureNashAgent),
    ("Mixed Nash", MixedNashAgent),
    ("Belief learning", BeliefLearningAgent),
    ("Sequential", SequentialAgent),
]


def is_ready(agent_class):
    """Return False while an agent is still unwritten."""
    agent = agent_class(INTERSECTION_A)
    try:
        agent.choose_action(balanced_game(), Queues(14, 10))
    except NotImplementedError:
        return False
    return True


def available_agents():
    """Return (name, agent_class) for every agent that can already play."""
    ready_agents = []
    for agent_name, agent_class in ALL_AGENTS:
        if is_ready(agent_class):
            ready_agents.append((agent_name, agent_class))
    return ready_agents


class RushHourSwitch:
    """A demand profile that can be turned to rush hour while the simulation runs."""

    def __init__(self):
        self.is_on = False

    def __call__(self, round_number):
        if self.is_on:
            return RUSH_HOUR_RATES
        return NORMAL_RATES


@dataclass
class RoundRecord:
    """Everything that happened in one round. Lists are in the order [A, B]."""

    round_number: int
    payoff_game: object
    queues_before: list
    queues_after: list
    actions: list
    cleared: list
    arrivals: list

    def cars_waiting(self):
        total = 0
        for queues in self.queues_after:
            total += queues.east_west + queues.north_south
        return total

    def cars_cleared(self):
        return sum(self.cleared)


def copy_queues(queues_list):
    """Copy the queues, because the environment changes its own objects every round."""
    copies = []
    for queues in queues_list:
        copies.append(Queues(queues.east_west, queues.north_south))
    return copies


def find_arrivals(before, after, action, cleared):
    """Work out how many new cars arrived at one intersection."""
    new_east_west = after.east_west - before.east_west
    new_north_south = after.north_south - before.north_south
    if action == EW_GREEN:
        new_east_west += cleared
    else:
        new_north_south += cleared
    return Queues(new_east_west, new_north_south)


class LiveSimulation:
    """Two agents of the same class playing against the environment."""

    def __init__(self, agent_class, random_seed, demand_profile):
        self.environment = TrafficEnvironment(random_seed, demand_profile)
        self.agents = [agent_class(INTERSECTION_A), agent_class(INTERSECTION_B)]
        self.records = []

    def play_round(self):
        queues_before = copy_queues(self.environment.queues)
        queues_a, queues_b = self.environment.queues
        payoff_game = build_game(queues_a, queues_b)

        agent_a, agent_b = self.agents
        action_a = agent_a.choose_action(payoff_game, queues_a)
        action_b = agent_b.choose_action(payoff_game, queues_b)
        cleared_a, cleared_b = self.environment.step(action_a, action_b)
        agent_a.observe(action_b)
        agent_b.observe(action_a)

        queues_after = copy_queues(self.environment.queues)
        actions = [action_a, action_b]
        cleared = [cleared_a, cleared_b]
        arrivals = []
        for player in [INTERSECTION_A, INTERSECTION_B]:
            new_cars = find_arrivals(
                queues_before[player], queues_after[player], actions[player], cleared[player]
            )
            arrivals.append(new_cars)

        record = RoundRecord(
            round_number=len(self.records),
            payoff_game=payoff_game,
            queues_before=queues_before,
            queues_after=queues_after,
            actions=actions,
            cleared=cleared,
            arrivals=arrivals,
        )
        self.records.append(record)
        return record

    def waiting_history(self):
        history = []
        for record in self.records:
            history.append(record.cars_waiting())
        return history

    def average_waiting(self):
        if not self.records:
            return 0.0
        return sum(self.waiting_history()) / len(self.records)

    def coordination_rate(self):
        if not self.records:
            return 0.0
        matching_rounds = 0
        for record in self.records:
            if record.actions[INTERSECTION_A] == record.actions[INTERSECTION_B]:
                matching_rounds += 1
        return matching_rounds / len(self.records)
