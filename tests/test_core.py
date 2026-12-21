from src.agents import FixedTimeAgent
from src.game import EW_GREEN, INTERSECTION_B, NS_GREEN, balanced_game
from src.simulation import run_simulation


def test_payoff_orientation():
    game = balanced_game()
    assert game.payoff(INTERSECTION_B, NS_GREEN, EW_GREEN) == 8
    assert game.payoffs_b[EW_GREEN, NS_GREEN] == 8


def test_simulation_is_repeatable():
    first_run = run_simulation(FixedTimeAgent, random_seed=3)
    second_run = run_simulation(FixedTimeAgent, random_seed=3)
    assert len(first_run) == 200
    assert first_run.equals(second_run)
