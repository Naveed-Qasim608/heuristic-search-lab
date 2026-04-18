"""
Unit tests for heuristic consistency (triangle inequality).
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from src.grid_world import GridWorld
from src.heuristics import (
    heuristic_manhattan,
    heuristic_euclidean,
    heuristic_chebyshev,
    heuristic_zero
)


def test_manhattan_consistency():
    """Test that Manhattan distance satisfies triangle inequality."""
    world = GridWorld(10, 10, [])
    goal = (9, 9)

    for x in range(10):
        for y in range(10):
            node = (x, y)
            if not world.is_valid(x, y):
                continue

            h_node = heuristic_manhattan(node, goal)

            for neighbor in world.neighbors(node):
                h_neighbor = heuristic_manhattan(neighbor, goal)
                step_cost = 1
                # Consistency: h(n) <= cost(n, n') + h(n')
                assert h_node <= step_cost + h_neighbor + 1e-9, \
                    f"Consistency violated at {node} -> {neighbor}"


def test_euclidean_consistency():
    """Test that Euclidean distance satisfies triangle inequality."""
    world = GridWorld(10, 10, [])
    goal = (9, 9)

    for x in range(10):
        for y in range(10):
            node = (x, y)
            if not world.is_valid(x, y):
                continue

            h_node = heuristic_euclidean(node, goal)

            for neighbor in world.neighbors(node):
                h_neighbor = heuristic_euclidean(neighbor, goal)
                step_cost = 1
                assert h_node <= step_cost + h_neighbor + 1e-9, \
                    f"Consistency violated at {node} -> {neighbor}"


def test_zero_heuristic_admissible():
    """Zero heuristic should always return 0."""
    for x in range(10):
        for y in range(10):
            assert heuristic_zero((x, y), (9, 9)) == 0.0


def test_manhattan_non_negative():
    """Manhattan distance should always be non-negative."""
    for x in range(10):
        for y in range(10):
            assert heuristic_manhattan((x, y), (5, 5)) >= 0


def test_euclidean_non_negative():
    """Euclidean distance should always be non-negative."""
    for x in range(10):
        for y in range(10):
            assert heuristic_euclidean((x, y), (5, 5)) >= 0


def test_chebyshev_non_negative():
    """Chebyshev distance should always be non-negative."""
    for x in range(10):
        for y in range(10):
            assert heuristic_chebyshev((x, y), (5, 5)) >= 0


def test_heuristic_at_goal_is_zero():
    """All heuristics should return 0 at the goal."""
    goal = (5, 5)
    assert heuristic_manhattan(goal, goal) == 0
    assert heuristic_euclidean(goal, goal) == 0
    assert heuristic_chebyshev(goal, goal) == 0
    assert heuristic_zero(goal, goal) == 0
