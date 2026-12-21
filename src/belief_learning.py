"""MEMBER 5: beliefs, prediction of the opponent, and learning (fictitious play)."""
from src.agents import TrafficAgent


class OpponentBelief:
    """Counts the opponent's past actions and turns them into probabilities."""

    def __init__(self):
        # Start with one imaginary observation of each action (a uniform belief).
        self.action_counts = [1, 1, 1]

    def update(self, observed_action):
        """Record one observed opponent action."""
        raise NotImplementedError("Member 5: update")

    def probabilities(self):
        """Return a list with the predicted probability of each action."""
        raise NotImplementedError("Member 5: probabilities")


def best_response_to_belief(game, player, opponent_probabilities):
    """Return the action with the highest expected payoff given the belief.

    Break ties with the lowest action number.
    """
    raise NotImplementedError("Member 5: best_response_to_belief")


class BeliefLearningAgent(TrafficAgent):
    """Best respond to the current belief, then update the belief in observe()."""

    name = "belief_learning"

    def __init__(self, player):
        super().__init__(player)
        self.belief = OpponentBelief()

    def choose_action(self, game, own_queues):
        raise NotImplementedError("Member 5: BeliefLearningAgent.choose_action")

    def observe(self, opponent_action):
        raise NotImplementedError("Member 5: BeliefLearningAgent.observe")
