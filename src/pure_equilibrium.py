"""MEMBER 3: best response, pure Nash equilibrium and a Nash agent."""
from src.agents import TrafficAgent


def best_responses(game, player, opponent_action):
    """Return a list of every action with the highest payoff (keep ties)."""
    raise NotImplementedError("Member 3: best_responses")


def pure_nash_equilibria(game):
    """Return a list of (action_a, action_b) where both are best responses."""
    raise NotImplementedError("Member 3: pure_nash_equilibria")


class PureNashAgent(TrafficAgent):
    """Play this player's part of the pure equilibrium with the highest total payoff.

    Both signals use the same rule, so they select the same equilibrium. If there is
    no pure equilibrium, use longest_queue_action.
    """

    name = "pure_nash"

    def choose_action(self, game, own_queues):
        raise NotImplementedError("Member 3: PureNashAgent")
