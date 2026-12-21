from src.agents import FixedTimeAgent, LongestQueueAgent
from src.environment import constant_demand
from src.experiments import payoff_table, rush_hour_demand, run_experiments
from src.game import balanced_game


def test_payoff_table():
    table = payoff_table(balanced_game())
    assert table.shape == (3, 3)
    assert table.loc["EW_GREEN", "EW_GREEN"] == "(14, 14)"
    assert table.loc["EW_GREEN", "NS_GREEN"] == "(6, 8)"


def test_rush_hour_demand():
    assert rush_hour_demand(69)["east_west"] == 6
    assert rush_hour_demand(70)["east_west"] == 8
    assert rush_hour_demand(129)["east_west"] == 8
    assert rush_hour_demand(130)["east_west"] == 6


def test_run_experiments():
    profiles = {"constant": constant_demand, "rush_hour": rush_hour_demand}
    results = run_experiments([FixedTimeAgent, LongestQueueAgent], profiles, [1, 2, 3])
    assert len(results) == 12
    for column in ["agent", "demand", "seed", "average_cars_waiting"]:
        assert column in results.columns
