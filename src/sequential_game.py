"""MEMBER 6 (part 1): extensive form and backward induction."""
from src.agents import TrafficAgent
from src.game import ACTIONS, INTERSECTION_A, INTERSECTION_B


def follower_response(game, leader_action):
    """Return B's best action after seeing A's action (ties: lowest number)."""
    # max() keeps the first best item, so ties go to the lowest action number.
    return max(ACTIONS, key=lambda action_b: game.payoff(INTERSECTION_B, action_b, leader_action))


def backward_induction(game):
    """Return (action_a, action_b) when A moves first and B observes A's move.

    Solve B's decision for every A action first, then choose A's best action.
    Break ties with the lowest action number.
    """
    def leader_payoff(action_a):
        # What A gets once B has answered in the best way for B.
        action_b = follower_response(game, action_a)
        return game.payoff(INTERSECTION_A, action_a, action_b)

    best_a = max(ACTIONS, key=leader_payoff)
    return best_a, follower_response(game, best_a)


class SequentialAgent(TrafficAgent):
    """Play this player's action on the backward-induction path."""

    name = "sequential"

    def choose_action(self, game, own_queues):
        return backward_induction(game)[self.player]
