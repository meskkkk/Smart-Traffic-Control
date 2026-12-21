"""Strict dominance, iterated elimination and a dominance agent."""
from src.agents import TrafficAgent, longest_queue_action
from src.game import INTERSECTION_A, INTERSECTION_B, ACTIONS


def _other_player(player):
    return INTERSECTION_B if player == INTERSECTION_A else INTERSECTION_A


def is_strictly_dominated(game, player, action, own_actions, opponent_actions):
    if not opponent_actions:
        return False
    for other_action in own_actions:
        if other_action == action:
            continue
        # other_action must be strictly better against every opponent action
        if all(
            game.payoff(player, other_action, opponent_action)
            > game.payoff(player, action, opponent_action)
            for opponent_action in opponent_actions
        ):
            return True
    return False


def iterated_elimination(game):
    remaining = {INTERSECTION_A: list(ACTIONS), INTERSECTION_B: list(ACTIONS)}
    elimination_log = []
    round_number = 0

    while True:
        round_number += 1

        # Find dominated actions of both players first
        dominated = {}
        for player in (INTERSECTION_A, INTERSECTION_B):
            opponent_actions = remaining[_other_player(player)]
            dominated[player] = [
                action
                for action in remaining[player]
                if is_strictly_dominated(
                    game, player, action, remaining[player], opponent_actions
                )
            ]

        # Stop when nothing can be removed
        if not dominated[INTERSECTION_A] and not dominated[INTERSECTION_B]:
            break

        # Then remove them and log each step
        for player in (INTERSECTION_A, INTERSECTION_B):
            for action in dominated[player]:
                remaining[player].remove(action)
                elimination_log.append((round_number, player, action))

    return remaining[INTERSECTION_A], remaining[INTERSECTION_B], elimination_log


class DominanceAgent(TrafficAgent):
    """Plays the action left after iterated elimination."""

    name = "dominance"

    def choose_action(self, game, own_queues):
        remaining_a, remaining_b, _ = iterated_elimination(game)
        if self.player == INTERSECTION_A:
            own_actions, opponent_actions = remaining_a, remaining_b
        else:
            own_actions, opponent_actions = remaining_b, remaining_a

        # Fallback, should not happen
        if not own_actions or not opponent_actions:
            return longest_queue_action(own_queues)

        # Lowest payoff this action can get
        def worst_case(action):
            return min(
                game.payoff(self.player, action, opponent_action)
                for opponent_action in opponent_actions
            )

        # Best worst case, ties go to the lowest action number
        return min(sorted(own_actions), key=lambda action: -worst_case(action))
