"""MEMBER 6 (part 2): charts for the performance analysis."""


def plot_agent_comparison(results, output_path):
    """Save a bar chart of mean average_cars_waiting per agent, grouped by demand.

    results is the DataFrame from run_experiments. Label both axes.
    """
    raise NotImplementedError("Member 6: plot_agent_comparison")


def plot_queue_over_time(histories, output_path):
    """Save a line chart of cars_waiting by round, one line per agent.

    histories is a dictionary {agent_name: DataFrame from run_simulation}.
    """
    raise NotImplementedError("Member 6: plot_queue_over_time")
