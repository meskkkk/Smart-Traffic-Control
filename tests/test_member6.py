import pandas as pd

from src.charts import plot_agent_comparison, plot_queue_over_time
from src.game import (EW_GREEN, INTERSECTION_B, NS_GREEN, Queues, balanced_game,
                      north_south_rush_game)
from src.sequential_game import SequentialAgent, backward_induction, follower_response


def test_follower_response():
    assert follower_response(balanced_game(), EW_GREEN) == EW_GREEN
    assert follower_response(balanced_game(), NS_GREEN) == NS_GREEN


def test_backward_induction():
    assert backward_induction(balanced_game()) == (EW_GREEN, EW_GREEN)
    assert backward_induction(north_south_rush_game()) == (NS_GREEN, NS_GREEN)
    agent = SequentialAgent(INTERSECTION_B)
    assert agent.choose_action(balanced_game(), Queues(14, 8)) == EW_GREEN


def test_charts_are_saved(tmp_path):
    # Small made-up table, so Member 6 does not need to wait for Member 1.
    results = pd.DataFrame({
        "agent": ["first", "second", "first", "second"],
        "demand": ["constant", "constant", "rush_hour", "rush_hour"],
        "average_cars_waiting": [20, 15, 40, 30],
    })
    histories = {"first": pd.DataFrame({"round": [0, 1], "cars_waiting": [5, 6]})}
    comparison_path = tmp_path / "comparison.png"
    timeline_path = tmp_path / "timeline.png"
    plot_agent_comparison(results, comparison_path)
    plot_queue_over_time(histories, timeline_path)
    assert comparison_path.stat().st_size > 0
    assert timeline_path.stat().st_size > 0
