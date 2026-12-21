"""MEMBER 1: normal form, rush-hour demand and the experiment runner."""
from src.simulation import run_simulation, summarise_simulation


def payoff_table(game):
    """Return a 3x3 pandas DataFrame showing the normal form.

    Rows are A's actions and columns are B's, both labelled with ACTION_NAMES.
    Each cell is text such as "(14, 8)": A's payoff first, then B's, no decimals.
    """
    raise NotImplementedError("Member 1: payoff_table")


def rush_hour_demand(round_number):
    """Return arrival rates that change over the day.

    Rounds 0-69: NORMAL_RATES. Rounds 70-129: east_west 8, north_south 4.
    Round 130 onwards: NORMAL_RATES again.
    """
    raise NotImplementedError("Member 1: rush_hour_demand")


def run_experiments(agent_classes, demand_profiles, random_seeds):
    """Run every agent on every demand profile and every seed.

    demand_profiles is a dictionary such as {"constant": constant_demand}.
    Return a DataFrame with one row per run and the columns agent, demand, seed,
    plus every measure returned by summarise_simulation.
    """
    raise NotImplementedError("Member 1: run_experiments")
