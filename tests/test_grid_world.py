"""
Unit tests for GridWorld.
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from src.grid_world import GridWorld


def test_grid_creation():
    world = GridWorld(10, 10)
    assert world.width == 10
    assert world.height == 10
    assert len(world.obstacles) == 0


def test_obstacle_blocking():
    world = GridWorld(5, 5, [(2, 2)])
    assert not world.is_valid(2, 2)
    assert world.is_valid(1, 1)


def test_out_of_bounds():
    world = GridWorld(5, 5)
    assert not world.is_valid(-1, 0)
    assert not world.is_valid(0, -1)
    assert not world.is_valid(5, 0)
    assert not world.is_valid(0, 5)


def test_neighbors_center():
    world = GridWorld(5, 5)
    neighbors = world.neighbors((2, 2))
    assert len(neighbors) == 4
    assert (3, 2) in neighbors
    assert (1, 2) in neighbors
    assert (2, 3) in neighbors
    assert (2, 1) in neighbors


def test_neighbors_corner():
    world = GridWorld(5, 5)
    neighbors = world.neighbors((0, 0))
    assert len(neighbors) == 2


def test_maze_creation():
    for maze_type in ['empty', 'sparse', 'dense', 'spiral', 'default']:
        world = GridWorld.create_maze(maze_type, 10)
        assert world.width == 10
        assert world.height == 10
