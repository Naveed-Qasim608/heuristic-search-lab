#!/usr/bin/env python3
"""
Compare heuristics on a single maze and plot results.
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.grid_world import GridWorld
from src.evaluator import HeuristicEvaluator
from src.visualizer import PathVisualizer
from src.heuristics import HEURISTICS
from src.a_star import a_star


def compare_heuristics():
    world = GridWorld.create_maze('default', 15)
    start, goal = (0, 0), (14, 14)

    print("Comparing all heuristics on DEFAULT maze (15x15)")
    print("=" * 60)

    evaluator = HeuristicEvaluator(world, start, goal)
    results = evaluator.compare_all(test_optimization=True)

    # Show paths for each heuristic
    for name, heuristic in HEURISTICS.items():
        path, expansions, cost = a_star(world, start, goal, heuristic)
        if path:
            PathVisualizer.visualize_world(
                world, path=path, start=start, goal=goal,
                title=f"A* with {name} heuristic | Expansions: {expansions} | Cost: {cost}"
            )

    # Plot comparison chart
    PathVisualizer.plot_comparison(results)


if __name__ == "__main__":
    compare_heuristics()
