"""MEMBER 2: strict dominance, iterated elimination and a dominance agent."""
from src.agents import TrafficAgent


def is_strictly_dominated(game, player, action, own_actions, opponent_actions):
    """Return True if another action in own_actions is always strictly better.

    Only compare against opponent actions listed in opponent_actions.
    Checking domination by pure strategies is enough for this project.
    """
    raise NotImplementedError("Member 2: is_strictly_dominated")


def iterated_elimination(game):
    """Repeatedly remove strictly dominated actions until nothing changes.

    In each round, find all dominated actions of both players first, then remove them.
    Return (remaining_a, remaining_b, elimination_log). The first two are lists of
    actions. The log is a list of (round_number, player, action), starting at round 1.
    """
    raise NotImplementedError("Member 2: iterated_elimination")


class DominanceAgent(TrafficAgent):
    """Run iterated elimination, then play the surviving action.

    If several survive, choose the one with the best worst-case payoff against the
    opponent's surviving actions. Break ties with the lowest action number.
    """

    name = "dominance"

    def choose_action(self, game, own_queues):
        raise NotImplementedError("Member 2: DominanceAgent")
