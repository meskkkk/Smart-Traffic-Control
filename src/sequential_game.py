"""MEMBER 6 (part 1): extensive form and backward induction."""
from src.agents import TrafficAgent


def follower_response(game, leader_action):
    """Return B's best action after seeing A's action (ties: lowest number)."""
    raise NotImplementedError("Member 6: follower_response")


def backward_induction(game):
    """Return (action_a, action_b) when A moves first and B observes A's move.

    Solve B's decision for every A action first, then choose A's best action.
    Break ties with the lowest action number.
    """
    raise NotImplementedError("Member 6: backward_induction")


class SequentialAgent(TrafficAgent):
    """Play this player's action on the backward-induction path."""

    name = "sequential"

    def choose_action(self, game, own_queues):
        raise NotImplementedError("Member 6: SequentialAgent")
