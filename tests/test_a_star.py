"""
Unit tests for A* search algorithm.
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from src.grid_world import GridWorld
from src.a_star import a_star
from src.heuristics import heuristic_manhattan, heuristic_zero, heuristic_euclidean


def test_simple_path_found():
    world = GridWorld(5, 5)
    path, expansions, cost = a_star(world, (0, 0), (4, 4), heuristic_manhattan)
    assert path is not None
    assert path[0] == (0, 0)
    assert path[-1] == (4, 4)


def test_path_cost():
    world = GridWorld(5, 5)
    path, expansions, cost = a_star(world, (0, 0), (4, 4), heuristic_manhattan)
    assert cost == 8  # Manhattan distance on empty grid = optimal


def test_no_path_when_blocked():
    obstacles = [(i, 2) for i in range(5)]
    world = GridWorld(5, 5, obstacles)
    path, expansions, cost = a_star(world, (0, 0), (0, 4), heuristic_manhattan)
    assert path is None


def test_start_equals_goal():
    world = GridWorld(5, 5)
    path, expansions, cost = a_star(world, (2, 2), (2, 2), heuristic_manhattan)
    assert path is not None
    assert cost == 0


def test_zero_heuristic_finds_optimal():
    world = GridWorld(5, 5)
    path_zero, _, cost_zero = a_star(world, (0, 0), (4, 4), heuristic_zero)
    path_man, _, cost_man = a_star(world, (0, 0), (4, 4), heuristic_manhattan)
    assert cost_zero == cost_man


def test_optimization_same_result():
    world = GridWorld.create_maze('default', 10)
    start, goal = (0, 0), (9, 9)
    path_opt, _, cost_opt = a_star(world, start, goal, heuristic_manhattan, use_optimization=True)
    path_no_opt, _, cost_no_opt = a_star(world, start, goal, heuristic_manhattan, use_optimization=False)
    assert cost_opt == cost_no_opt
