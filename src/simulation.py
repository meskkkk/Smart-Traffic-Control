"""SHARED CORE (already working): runs two agents against the environment."""
import pandas as pd

from src.environment import TrafficEnvironment, constant_demand
from src.game import ACTION_NAMES, INTERSECTION_A, INTERSECTION_B, build_game


def run_simulation(agent_class, random_seed, rounds=200, demand_profile=constant_demand):
    """Return one row per round for two agents of the same class."""
    environment = TrafficEnvironment(random_seed, demand_profile)
    agent_a = agent_class(INTERSECTION_A)
    agent_b = agent_class(INTERSECTION_B)
    history = []
    for round_number in range(rounds):
        queues_a, queues_b = environment.queues
        game = build_game(queues_a, queues_b)
        action_a = agent_a.choose_action(game, queues_a)
        action_b = agent_b.choose_action(game, queues_b)
        cleared_a, cleared_b = environment.step(action_a, action_b)
        agent_a.observe(action_b)
        agent_b.observe(action_a)
        waiting_a = queues_a.east_west + queues_a.north_south
        waiting_b = queues_b.east_west + queues_b.north_south
        round_details = {
            "round": round_number,
            "action_a": ACTION_NAMES[action_a],
            "action_b": ACTION_NAMES[action_b],
            "cars_cleared": cleared_a + cleared_b,
            "cars_waiting": waiting_a + waiting_b,
        }
        history.append(round_details)
    return pd.DataFrame(history)


def summarise_simulation(history):
    """Return the performance measures used in the report."""
    same_action = history["action_a"] == history["action_b"]
    return {
        "average_cars_cleared": history["cars_cleared"].mean(),
        "average_cars_waiting": history["cars_waiting"].mean(),
        "maximum_cars_waiting": history["cars_waiting"].max(),
        "coordination_rate": same_action.mean(),
    }
