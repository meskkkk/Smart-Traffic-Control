"""FINAL RUN: use this once all six members have finished. Creates everything in results/."""
from src.agents import FixedTimeAgent, LongestQueueAgent
from src.belief_learning import BeliefLearningAgent
from src.charts import plot_agent_comparison, plot_queue_over_time
from src.dominance import DominanceAgent
from src.environment import constant_demand
from src.experiments import payoff_table, rush_hour_demand, run_experiments
from src.game import balanced_game
from src.mixed_equilibrium import MixedNashAgent
from src.pure_equilibrium import PureNashAgent
from src.sequential_game import SequentialAgent
from src.simulation import run_simulation

AGENT_CLASSES = [
    FixedTimeAgent,
    LongestQueueAgent,
    DominanceAgent,
    PureNashAgent,
    MixedNashAgent,
    BeliefLearningAgent,
    SequentialAgent,
]


def main():
    payoff_table(balanced_game()).to_csv("results/payoff_table.csv")
    demand_profiles = {"constant": constant_demand, "rush_hour": rush_hour_demand}
    results = run_experiments(AGENT_CLASSES, demand_profiles, random_seeds=range(20))
    results.to_csv("results/all_runs.csv", index=False)

    measures = ["average_cars_cleared", "average_cars_waiting",
                "maximum_cars_waiting", "coordination_rate"]
    summary = results.groupby(["demand", "agent"])[measures].mean()
    summary.to_csv("results/summary.csv")
    print(summary.round(2).to_string())

    histories = {}
    for agent_class in AGENT_CLASSES:
        histories[agent_class.name] = run_simulation(
            agent_class, random_seed=1, demand_profile=rush_hour_demand
        )
    plot_agent_comparison(results, "results/agent_comparison.png")
    plot_queue_over_time(histories, "results/queue_over_time.png")


if __name__ == "__main__":
    main()
