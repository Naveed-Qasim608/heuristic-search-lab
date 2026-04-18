#!/usr/bin/env python3
"""
Test admissibility of all heuristics across multiple mazes.
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.grid_world import GridWorld
from src.evaluator import HeuristicEvaluator
from src.heuristics import HEURISTICS


def test_admissibility():
    maze_types = ['empty', 'sparse', 'dense', 'spiral', 'default']

    print("Admissibility Test for All Heuristics")
    print("=" * 60)

    for maze_type in maze_types:
        print(f"\nMaze: {maze_type.upper()}")
        world = GridWorld.create_maze(maze_type, 12)
        evaluator = HeuristicEvaluator(world, (0, 0), (11, 11))

        for name, heuristic in HEURISTICS.items():
            is_adm, opt_cost, h_cost = evaluator.test_admissibility(heuristic)
            status = "ADMISSIBLE" if is_adm else "NOT ADMISSIBLE"
            if opt_cost == float('inf'):
                print(f"  {name:12} -> No path exists in this maze")
            else:
                print(f"  {name:12} -> {status} | Optimal={opt_cost}, Found={h_cost}")


if __name__ == "__main__":
    test_admissibility()
