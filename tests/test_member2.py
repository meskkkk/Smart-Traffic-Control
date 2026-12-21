from src.dominance import DominanceAgent, is_strictly_dominated, iterated_elimination
from src.game import (ACTIONS, EW_GREEN, HOLD_RED, INTERSECTION_A, INTERSECTION_B,
                      NS_GREEN, Queues, balanced_game, north_south_rush_game)


def test_hold_red_is_dominated():
    game = balanced_game()
    assert is_strictly_dominated(game, INTERSECTION_A, HOLD_RED, ACTIONS, ACTIONS)
    assert not is_strictly_dominated(game, INTERSECTION_A, EW_GREEN, ACTIONS, ACTIONS)


def test_elimination_takes_two_rounds():
    remaining_a, remaining_b, log = iterated_elimination(north_south_rush_game())
    assert remaining_a == [NS_GREEN]
    assert remaining_b == [NS_GREEN]
    assert set(log) == {
        (1, INTERSECTION_A, HOLD_RED),
        (1, INTERSECTION_B, HOLD_RED),
        (1, INTERSECTION_B, EW_GREEN),
        (2, INTERSECTION_A, EW_GREEN),
    }


def test_balanced_game_is_not_fully_solved():
    remaining_a, remaining_b, log = iterated_elimination(balanced_game())
    assert remaining_a == [EW_GREEN, NS_GREEN]
    assert remaining_b == [EW_GREEN, NS_GREEN]


def test_agent_uses_best_worst_case():
    agent = DominanceAgent(INTERSECTION_A)
    assert agent.choose_action(balanced_game(), Queues(14, 10)) == NS_GREEN
