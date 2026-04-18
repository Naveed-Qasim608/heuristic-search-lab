"""
Unit tests for heuristic functions.
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import math
import pytest
from src.heuristics import (
    heuristic_zero,
    heuristic_manhattan,
    heuristic_euclidean,
    heuristic_chebyshev,
    HEURISTICS
)


def test_manhattan_known_values():
    assert heuristic_manhattan((0, 0), (3, 4)) == 7
    assert heuristic_manhattan((1, 1), (4, 5)) == 7
    assert heuristic_manhattan((5, 5), (5, 5)) == 0


def test_euclidean_known_values():
    assert abs(heuristic_euclidean((0, 0), (3, 4)) - 5.0) < 1e-9
    assert heuristic_euclidean((5, 5), (5, 5)) == 0.0


def test_chebyshev_known_values():
    assert heuristic_chebyshev((0, 0), (3, 4)) == 4
    assert heuristic_chebyshev((0, 0), (4, 3)) == 4
    assert heuristic_chebyshev((5, 5), (5, 5)) == 0


def test_zero_always_zero():
    for x in range(5):
        for y in range(5):
            assert heuristic_zero((x, y), (9, 9)) == 0.0


def test_heuristics_dict_keys():
    assert 'zero' in HEURISTICS
    assert 'manhattan' in HEURISTICS
    assert 'euclidean' in HEURISTICS
    assert 'chebyshev' in HEURISTICS


def test_manhattan_admissible_vs_euclidean():
    """Manhattan >= Euclidean for 4-directional movement (both admissible)."""
    goal = (9, 9)
    for x in range(10):
        for y in range(10):
            m = heuristic_manhattan((x, y), goal)
            e = heuristic_euclidean((x, y), goal)
            assert m >= e - 1e-9
