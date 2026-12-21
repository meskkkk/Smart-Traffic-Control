"""Demo that works from day one: compares the two baseline agents."""
import pandas as pd

from src.agents import FixedTimeAgent, LongestQueueAgent
from src.game import ACTION_NAMES, balanced_game
from src.simulation import run_simulation, summarise_simulation


def main():
    game = balanced_game()
    print("Actions, in matrix order:", ACTION_NAMES)
    print("Payoffs of A (rows = A, columns = B):")
    print(game.payoffs_a)
    print("Payoffs of B (rows = A, columns = B):")
    print(game.payoffs_b)

    summaries = []
    for agent_class in [FixedTimeAgent, LongestQueueAgent]:
        history = run_simulation(agent_class, random_seed=1)
        summary = summarise_simulation(history)
        summary["agent"] = agent_class.name
        summaries.append(summary)
    comparison = pd.DataFrame(summaries).set_index("agent")
    comparison.to_csv("results/baseline_results.csv")
    print("\nBaseline comparison (200 rounds):")
    print(comparison.round(2).to_string())


if __name__ == "__main__":
    main()
