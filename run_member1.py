"""MEMBER 1: results that do not need the other members' code."""
from src.agents import FixedTimeAgent, LongestQueueAgent
from src.environment import constant_demand
from src.experiments import payoff_table, rush_hour_demand, run_experiments
from src.game import balanced_game
from src.simulation import run_simulation

MEASURES = [
    "average_cars_cleared",
    "average_cars_waiting",
    "maximum_cars_waiting",
    "coordination_rate",
]


def main():
    normal_form = payoff_table(balanced_game())
    normal_form.to_csv("results/payoff_table.csv")
    print(normal_form.to_string())

    agent_classes = [FixedTimeAgent, LongestQueueAgent]
    demand_profiles = {"constant": constant_demand, "rush_hour": rush_hour_demand}
    results = run_experiments(agent_classes, demand_profiles, random_seeds=range(20))
    results.to_csv("results/member1_baseline_runs.csv", index=False)
    summary = results.groupby(["demand", "agent"])[MEASURES].mean()
    summary.to_csv("results/member1_baseline_summary.csv")
    print()
    print(summary.round(2).to_string())

    print("\nFirst rounds of one simulation (longest_queue, seed 1):")
    history = run_simulation(LongestQueueAgent, random_seed=1)
    print(history.head(3).to_string(index=False))


if __name__ == "__main__":
    main()
