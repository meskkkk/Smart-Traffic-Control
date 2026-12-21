import pytest

from src.game import (EW_GREEN, INTERSECTION_A, INTERSECTION_B, NS_GREEN, Queues,
                      balanced_game, north_south_rush_game)
from src.mixed_equilibrium import MixedNashAgent, expected_payoff, mixed_nash_equilibrium


def test_mixed_equilibrium():
    probabilities_a, probabilities_b = mixed_nash_equilibrium(balanced_game())
    assert probabilities_a == pytest.approx([0.25, 0.75, 0])
    assert probabilities_b == pytest.approx([0.5, 0.5, 0])


def test_expected_payoffs_at_equilibrium():
    game = balanced_game()
    probabilities_a = [0.25, 0.75, 0]
    probabilities_b = [0.5, 0.5, 0]
    payoff_a = expected_payoff(game, INTERSECTION_A, probabilities_a, probabilities_b)
    payoff_b = expected_payoff(game, INTERSECTION_B, probabilities_b, probabilities_a)
    assert payoff_a == pytest.approx(10)
    assert payoff_b == pytest.approx(8)


def test_no_mixed_equilibrium():
    assert mixed_nash_equilibrium(north_south_rush_game()) is None


def test_agent_follows_probabilities():
    agent = MixedNashAgent(INTERSECTION_A)
    east_west_count = 0
    for draw_number in range(2000):
        if agent.choose_action(balanced_game(), Queues(14, 10)) == EW_GREEN:
            east_west_count += 1
    assert east_west_count / 2000 == pytest.approx(0.25, abs=0.05)
    assert agent.choose_action(north_south_rush_game(), Queues(3, 9)) == NS_GREEN
