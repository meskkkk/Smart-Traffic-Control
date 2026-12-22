"""MEMBER 4: mixed strategies, mixed Nash equilibrium and a mixed agent."""
import numpy as np

from src.agents import TrafficAgent, longest_queue_action
from src.game import ACTIONS, EW_GREEN, INTERSECTION_A, INTERSECTION_B, NS_GREEN


def expected_payoff(game, player, own_probabilities, opponent_probabilities):
    """Return the expected payoff when both players use mixed strategies.

    Each argument is a list of three probabilities in ACTIONS order.
    """
    total_payoff = 0.0
    for own_action in ACTIONS:
        for opponent_action in ACTIONS:
            chance = own_probabilities[own_action] * opponent_probabilities[opponent_action]
            payoff = game.payoff(player, own_action, opponent_action)
            total_payoff += chance * payoff
    return total_payoff


def indifference_probability(game, player):
    """Return how often the other player must play EW_GREEN to make this player indifferent.

    "Indifferent" means EW_GREEN and NS_GREEN give this player the same expected payoff.
    Return None if the equation has no single solution between 0 and 1.
    """
    ew_against_ew = game.payoff(player, EW_GREEN, EW_GREEN)
    ew_against_ns = game.payoff(player, EW_GREEN, NS_GREEN)
    ns_against_ew = game.payoff(player, NS_GREEN, EW_GREEN)
    ns_against_ns = game.payoff(player, NS_GREEN, NS_GREEN)

    # With q = chance that the other player plays EW_GREEN, solve:
    # q * ew_against_ew + (1 - q) * ew_against_ns = q * ns_against_ew + (1 - q) * ns_against_ns
    numerator = ns_against_ns - ew_against_ns
    denominator = ew_against_ew - ew_against_ns - ns_against_ew + ns_against_ns
    if denominator == 0:
        return None

    probability = float(numerator / denominator)
    if probability <= 0 or probability >= 1:
        return None
    return probability


def mixed_nash_equilibrium(game):
    """Solve the EW_GREEN / NS_GREEN part of the game with the indifference method.

    A's probability makes B indifferent, and B's probability makes A indifferent.
    Return (probabilities_a, probabilities_b), each a list of three probabilities in
    ACTIONS order with HOLD_RED equal to 0. Return None if the denominator is zero
    or if a probability is not strictly between 0 and 1.
    """
    # A's probability is chosen to make B indifferent, and the other way round.
    ew_chance_a = indifference_probability(game, INTERSECTION_B)
    ew_chance_b = indifference_probability(game, INTERSECTION_A)
    if ew_chance_a is None or ew_chance_b is None:
        return None

    probabilities_a = [ew_chance_a, 1 - ew_chance_a, 0.0]
    probabilities_b = [ew_chance_b, 1 - ew_chance_b, 0.0]
    return probabilities_a, probabilities_b


class MixedNashAgent(TrafficAgent):
    """Draw an action from the mixed equilibrium, or use longest_queue_action if None."""

    name = "mixed_nash"

    def __init__(self, player):
        super().__init__(player)
        self.random_generator = np.random.default_rng(100 + player)

    def choose_action(self, game, own_queues):
        equilibrium = mixed_nash_equilibrium(game)
        if equilibrium is None:
            return longest_queue_action(own_queues)

        own_probabilities = equilibrium[self.player]
        action = self.random_generator.choice(ACTIONS, p=own_probabilities)
        return int(action)
