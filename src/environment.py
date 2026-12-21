"""SHARED CORE (already working): the road network the agents act on."""
import numpy as np

from src.game import EW_GREEN, INTERSECTION_A, INTERSECTION_B, Queues, cars_cleared

# Average number of cars arriving per round at each intersection
NORMAL_RATES = {"east_west": 6, "north_south": 4}


def constant_demand(round_number):
    """Return the same arrival rates in every round."""
    return NORMAL_RATES


class TrafficEnvironment:
    def __init__(self, random_seed, demand_profile=constant_demand):
        self.random_generator = np.random.default_rng(random_seed)
        self.demand_profile = demand_profile
        self.round_number = 0
        self.queues = [Queues(8, 8), Queues(8, 8)]

    def step(self, action_a, action_b):
        """Clear cars, add new arrivals, and return the cars cleared at A and B."""
        cleared_a = cars_cleared(self.queues[INTERSECTION_A], action_a, action_b)
        cleared_b = cars_cleared(self.queues[INTERSECTION_B], action_b, action_a)
        self._remove_cars(self.queues[INTERSECTION_A], action_a, cleared_a)
        self._remove_cars(self.queues[INTERSECTION_B], action_b, cleared_b)
        self._add_arrivals()
        self.round_number += 1
        return cleared_a, cleared_b

    def _remove_cars(self, queues, action, cleared):
        if action == EW_GREEN:
            queues.east_west -= cleared
        else:
            queues.north_south -= cleared

    def _add_arrivals(self):
        rates = self.demand_profile(self.round_number)
        for queues in self.queues:
            queues.east_west += int(self.random_generator.poisson(rates["east_west"]))
            queues.north_south += int(self.random_generator.poisson(rates["north_south"]))
