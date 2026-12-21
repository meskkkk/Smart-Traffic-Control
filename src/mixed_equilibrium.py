"""MEMBER 4: mixed strategies, mixed Nash equilibrium and a mixed agent."""
import numpy as np

from src.agents import TrafficAgent


def expected_payoff(game, player, own_probabilities, opponent_probabilities):
    """Return the expected payoff when both players use mixed strategies.

    Each argument is a list of three probabilities in ACTIONS order.
    """
    raise NotImplementedError("Member 4: expected_payoff")


def mixed_nash_equilibrium(game):
    """Solve the EW_GREEN / NS_GREEN part of the game with the indifference method.

    A's probability makes B indifferent, and B's probability makes A indifferent.
    Return (probabilities_a, probabilities_b), each a list of three probabilities in
    ACTIONS order with HOLD_RED equal to 0. Return None if the denominator is zero
    or if a probability is not strictly between 0 and 1.
    """
    raise NotImplementedError("Member 4: mixed_nash_equilibrium")


class MixedNashAgent(TrafficAgent):
    """Draw an action from the mixed equilibrium, or use longest_queue_action if None."""

    name = "mixed_nash"

    def __init__(self, player):
        super().__init__(player)
        self.random_generator = np.random.default_rng(100 + player)

    def choose_action(self, game, own_queues):
        raise NotImplementedError("Member 4: MixedNashAgent")
