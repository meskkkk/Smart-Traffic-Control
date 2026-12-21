"""SHARED CORE (already working): the agent interface and two simple baselines."""
from src.game import EW_GREEN, NS_GREEN


def longest_queue_action(own_queues):
    """Give green to the longer queue. Also use this as the fallback in your agent."""
    if own_queues.east_west >= own_queues.north_south:
        return EW_GREEN
    return NS_GREEN


class TrafficAgent:
    """Every agent inherits from this class and implements choose_action."""

    name = "base"

    def __init__(self, player):
        self.player = player

    def choose_action(self, game, own_queues):
        raise NotImplementedError

    def observe(self, opponent_action):
        """Called after each round. Learning agents override this method."""


class FixedTimeAgent(TrafficAgent):
    """Baseline: a normal timer. Both signals switch together every round."""

    name = "fixed_time"

    def __init__(self, player):
        super().__init__(player)
        self.round_number = 0

    def choose_action(self, game, own_queues):
        action = EW_GREEN if self.round_number % 2 == 0 else NS_GREEN
        self.round_number += 1
        return action


class LongestQueueAgent(TrafficAgent):
    """Baseline: reacts to its own queues but ignores the other signal."""

    name = "longest_queue"

    def choose_action(self, game, own_queues):
        return longest_queue_action(own_queues)
