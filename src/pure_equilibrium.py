"""MEMBER 3: best response, pure Nash equilibrium and a Nash agent."""
from src.agents import TrafficAgent, longest_queue_action
from src.game import ACTIONS, INTERSECTION_A, INTERSECTION_B


def best_responses(game, player, opponent_action):
    """Return a list of every action with the highest payoff (keep ties)."""
    highest_payoff = None
    best_actions = []
    for own_action in ACTIONS:
        own_payoff = game.payoff(player, own_action, opponent_action)
        if highest_payoff is None or own_payoff > highest_payoff:
            highest_payoff = own_payoff
            best_actions = [own_action]
        elif own_payoff == highest_payoff:
            best_actions.append(own_action)
    return best_actions


def pure_nash_equilibria(game):
    """Return a list of (action_a, action_b) where both are best responses."""
    equilibria = []
    for action_a in ACTIONS:
        for action_b in ACTIONS:
            a_is_stable = action_a in best_responses(game, INTERSECTION_A, action_b)
            b_is_stable = action_b in best_responses(game, INTERSECTION_B, action_a)
            if a_is_stable and b_is_stable:
                equilibria.append((action_a, action_b))
    return equilibria


def total_payoff(game, equilibrium):
    """Return the cars cleared by both intersections together."""
    action_a, action_b = equilibrium
    payoff_a = game.payoff(INTERSECTION_A, action_a, action_b)
    payoff_b = game.payoff(INTERSECTION_B, action_b, action_a)
    return payoff_a + payoff_b


class PureNashAgent(TrafficAgent):
    """Play this player's part of the pure equilibrium with the highest total payoff.

    Both signals use the same rule, so they select the same equilibrium. If there is
    no pure equilibrium, use longest_queue_action.
    """

    name = "pure_nash"

    def choose_action(self, game, own_queues):
        equilibria = pure_nash_equilibria(game)
        if not equilibria:
            return longest_queue_action(own_queues)

        # On a tie the first equilibrium is kept, so both signals still agree.
        best_equilibrium = equilibria[0]
        for equilibrium in equilibria:
            if total_payoff(game, equilibrium) > total_payoff(game, best_equilibrium):
                best_equilibrium = equilibrium
        return best_equilibrium[self.player]
