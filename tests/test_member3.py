from src.game import (EW_GREEN, INTERSECTION_A, INTERSECTION_B, NS_GREEN, Queues,
                      TrafficGame, balanced_game, north_south_rush_game)
from src.pure_equilibrium import PureNashAgent, best_responses, pure_nash_equilibria


def test_best_responses():
    game = balanced_game()
    assert best_responses(game, INTERSECTION_A, EW_GREEN) == [EW_GREEN]
    assert best_responses(game, INTERSECTION_B, NS_GREEN) == [NS_GREEN]


def test_pure_equilibria():
    assert set(pure_nash_equilibria(balanced_game())) == {
        (EW_GREEN, EW_GREEN), (NS_GREEN, NS_GREEN)}
    assert pure_nash_equilibria(north_south_rush_game()) == [(NS_GREEN, NS_GREEN)]


def test_agent_selects_highest_total():
    agent = PureNashAgent(INTERSECTION_B)
    assert agent.choose_action(balanced_game(), Queues(14, 8)) == EW_GREEN


def test_agent_fallback_without_pure_equilibrium():
    payoffs_a = [[2, 1, 0], [1, 2, 0], [0, 0, -1]]
    payoffs_b = [[1, 2, 0], [2, 1, 0], [0, 0, -1]]
    game = TrafficGame(payoffs_a, payoffs_b)
    assert pure_nash_equilibria(game) == []
    agent = PureNashAgent(INTERSECTION_A)
    assert agent.choose_action(game, Queues(3, 9)) == NS_GREEN
