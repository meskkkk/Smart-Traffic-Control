"""MEMBER 6 (part 2): charts for the performance analysis."""
import matplotlib

matplotlib.use("Agg")  # save to files without opening a window
import matplotlib.pyplot as plt


def plot_agent_comparison(results, output_path):
    """Save a bar chart of mean average_cars_waiting per agent, grouped by demand.

    results is the DataFrame from run_experiments. Label both axes.
    """
    means = results.groupby(["agent", "demand"])["average_cars_waiting"].mean().unstack()
    axes = means.plot(kind="bar", figsize=(10, 5))
    axes.set_title("Average cars waiting per agent")
    axes.set_xlabel("Agent")
    axes.set_ylabel("Average cars waiting")
    axes.tick_params(axis="x", rotation=30)
    axes.figure.tight_layout()
    axes.figure.savefig(output_path, dpi=150)
    plt.close(axes.figure)


def plot_queue_over_time(histories, output_path):
    """Save a line chart of cars_waiting by round, one line per agent.

    histories is a dictionary {agent_name: DataFrame from run_simulation}.
    """
    figure, axes = plt.subplots(figsize=(10, 5))
    for agent_name, history in histories.items():
        axes.plot(history["round"], history["cars_waiting"], label=agent_name)
    axes.set_title("Cars waiting over time")
    axes.set_xlabel("Round")
    axes.set_ylabel("Cars waiting")
    axes.legend()
    figure.tight_layout()
    figure.savefig(output_path, dpi=150)
    plt.close(figure)
