"""MEMBER 5: beliefs, prediction of the opponent, and learning (fictitious play)."""
from src.agents import TrafficAgent
from src.game import ACTIONS


class OpponentBelief:
    """Counts the opponent's past actions and turns them into probabilities."""

    def __init__(self):
        # Start with one imaginary observation of each action (a uniform belief).
        self.action_counts = [1, 1, 1]

    def update(self, observed_action):
        """Record one observed opponent action."""
        # Add 1 to the count of the action we just saw.
        self.action_counts[observed_action] += 1

    def probabilities(self):
        """Return a list with the predicted probability of each action."""
        # Each count divided by the total.
        total = sum(self.action_counts)
        return [count / total for count in self.action_counts]


def best_response_to_belief(game, player, opponent_probabilities):
    """Return the action with the highest expected payoff given the belief.

    Break ties with the lowest action number.
    """
    best_action = None
    best_payoff = None
    for own_action in ACTIONS:
        # Average payoff: chance of each opponent action times what we would get.
        expected_payoff = 0
        for opponent_action in ACTIONS:
            chance = opponent_probabilities[opponent_action]
            payoff = game.payoff(player, own_action, opponent_action)
            expected_payoff += chance * payoff
        # Only a strictly higher value wins, so ties keep the lowest action number.
        if best_payoff is None or expected_payoff > best_payoff:
            best_action = own_action
            best_payoff = expected_payoff
    return best_action


class BeliefLearningAgent(TrafficAgent):
    """Best respond to the current belief, then update the belief in observe()."""

    name = "belief_learning"

    def __init__(self, player):
        super().__init__(player)
        self.belief = OpponentBelief()

    def choose_action(self, game, own_queues):
        # Guess the other light, then pick the best reply.
        probabilities = self.belief.probabilities()
        return best_response_to_belief(game, self.player, probabilities)

    def observe(self, opponent_action):
        # Remember what the other light actually did.
        self.belief.update(opponent_action)