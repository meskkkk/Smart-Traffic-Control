import pytest

from src.belief_learning import (BeliefLearningAgent, OpponentBelief,
                                 best_response_to_belief)
from src.game import EW_GREEN, INTERSECTION_A, NS_GREEN, Queues, balanced_game


def test_belief_update():
    belief = OpponentBelief()
    assert belief.probabilities() == pytest.approx([1 / 3, 1 / 3, 1 / 3])
    belief.update(EW_GREEN)
    assert belief.probabilities() == pytest.approx([0.5, 0.25, 0.25])


def test_best_response_to_belief():
    game = balanced_game()
    assert best_response_to_belief(game, INTERSECTION_A, [0.6, 0.4, 0]) == EW_GREEN
    assert best_response_to_belief(game, INTERSECTION_A, [0.4, 0.6, 0]) == NS_GREEN


def test_agent_learns():
    agent = BeliefLearningAgent(INTERSECTION_A)
    game = balanced_game()
    assert agent.choose_action(game, Queues(14, 10)) == NS_GREEN
    for observation_number in range(5):
        agent.observe(EW_GREEN)
    assert agent.choose_action(game, Queues(14, 10)) == EW_GREEN
