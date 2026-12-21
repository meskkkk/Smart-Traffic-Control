"""MEMBER 1: normal form, rush-hour demand and the experiment runner."""
import pandas as pd

from src.environment import NORMAL_RATES
from src.game import ACTION_NAMES, ACTIONS
from src.simulation import run_simulation, summarise_simulation

RUSH_HOUR_RATES = {"east_west": 8, "north_south": 4}
RUSH_HOUR_START = 70
RUSH_HOUR_END = 130  # the first round after the rush hour


def payoff_table(game):
    """Return a 3x3 DataFrame showing the normal form as "(A's payoff, B's payoff)"."""
    table = pd.DataFrame(index=ACTION_NAMES, columns=ACTION_NAMES, dtype=object)
    for action_a in ACTIONS:
        for action_b in ACTIONS:
            payoff_a = game.payoffs_a[action_a, action_b]
            payoff_b = game.payoffs_b[action_a, action_b]
            row_name = ACTION_NAMES[action_a]
            column_name = ACTION_NAMES[action_b]
            table.loc[row_name, column_name] = f"({payoff_a:.0f}, {payoff_b:.0f})"
    return table


def rush_hour_demand(round_number):
    """Return higher east-west arrivals in rounds 70 to 129, and normal rates otherwise."""
    if RUSH_HOUR_START <= round_number < RUSH_HOUR_END:
        return RUSH_HOUR_RATES
    return NORMAL_RATES


def run_experiments(agent_classes, demand_profiles, random_seeds):
    """Run every agent on every demand profile and seed, with one result row per run."""
    all_runs = []
    for agent_class in agent_classes:
        for demand_name, demand_profile in demand_profiles.items():
            for random_seed in random_seeds:
                history = run_simulation(
                    agent_class, random_seed, demand_profile=demand_profile
                )
                run_details = {
                    "agent": agent_class.name,
                    "demand": demand_name,
                    "seed": random_seed,
                }
                run_details.update(summarise_simulation(history))
                all_runs.append(run_details)
    return pd.DataFrame(all_runs)
