"""SHARED CORE (already working): the normal-form game between two traffic signals.

Agree with the whole team before changing this file, because everyone imports it.
"""
from dataclasses import dataclass

import numpy as np

# Players
INTERSECTION_A = 0
INTERSECTION_B = 1

# Actions (also the row and column numbers of the payoff matrices)
EW_GREEN = 0
NS_GREEN = 1
HOLD_RED = 2
ACTIONS = [EW_GREEN, NS_GREEN, HOLD_RED]
ACTION_NAMES = ["EW_GREEN", "NS_GREEN", "HOLD_RED"]

# Maximum cars an intersection can clear in one round
NS_CAPACITY = 10
EW_CAPACITY_GREEN_WAVE = 14  # the neighbour is also EW_GREEN
EW_CAPACITY_BLOCKED = 6      # the neighbour is not EW_GREEN, so the shared road backs up


@dataclass
class Queues:
    """Cars waiting at one intersection."""

    east_west: int
    north_south: int


def cars_cleared(queues, own_action, neighbour_action):
    """Return how many cars one intersection clears. This number is its payoff."""
    if own_action == HOLD_RED:
        return 0
    if own_action == NS_GREEN:
        return min(queues.north_south, NS_CAPACITY)
    if neighbour_action == EW_GREEN:
        return min(queues.east_west, EW_CAPACITY_GREEN_WAVE)
    return min(queues.east_west, EW_CAPACITY_BLOCKED)


class TrafficGame:
    """A two-player game. Both matrices are indexed [action_of_a, action_of_b]."""

    def __init__(self, payoffs_a, payoffs_b):
        self.payoffs_a = np.array(payoffs_a, dtype=float)
        self.payoffs_b = np.array(payoffs_b, dtype=float)

    def payoff(self, player, own_action, opponent_action):
        """Return a player's payoff without worrying about matrix orientation."""
        if player == INTERSECTION_A:
            return self.payoffs_a[own_action, opponent_action]
        return self.payoffs_b[opponent_action, own_action]


def build_game(queues_a, queues_b):
    """Build the payoff matrices for the current queues."""
    matrix_shape = (len(ACTIONS), len(ACTIONS))
    payoffs_a = np.zeros(matrix_shape)
    payoffs_b = np.zeros(matrix_shape)
    for action_a in ACTIONS:
        for action_b in ACTIONS:
            payoffs_a[action_a, action_b] = cars_cleared(queues_a, action_a, action_b)
            payoffs_b[action_a, action_b] = cars_cleared(queues_b, action_b, action_a)
    return TrafficGame(payoffs_a, payoffs_b)


def balanced_game():
    """Worked example 1: two pure equilibria and one mixed equilibrium."""
    queues_a = Queues(east_west=14, north_south=10)
    queues_b = Queues(east_west=14, north_south=8)
    return build_game(queues_a, queues_b)


def north_south_rush_game():
    """Worked example 2: solvable by iterated elimination."""
    queues_a = Queues(east_west=14, north_south=10)
    queues_b = Queues(east_west=8, north_south=10)
    return build_game(queues_a, queues_b)
