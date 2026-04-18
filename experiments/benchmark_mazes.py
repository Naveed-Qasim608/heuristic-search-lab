#!/usr/bin/env python3
"""
Benchmark heuristics across all maze types and sizes.
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd
from src.grid_world import GridWorld
from src.evaluator import HeuristicEvaluator
from src.visualizer import PathVisualizer


def benchmark_mazes():
    maze_types = ['empty', 'sparse', 'dense', 'spiral', 'default']
    sizes = [10, 15, 20]
    all_results = []

    print("Benchmarking Heuristics Across Maze Types and Sizes")
    print("=" * 60)

    for size in sizes:
        for maze_type in maze_types:
            print(f"\nSize={size} | Maze={maze_type.upper()}")
            world = GridWorld.create_maze(maze_type, size)
            start = (0, 0)
            goal = (size - 1, size - 1)

            evaluator = HeuristicEvaluator(world, start, goal)
            results = evaluator.compare_all(test_optimization=False)

            for r in results:
                r['maze_type'] = maze_type
                r['grid_size'] = size
                all_results.append(r)

    # Save combined results
    os.makedirs('results/data', exist_ok=True)
    df = pd.DataFrame(all_results)
    df.to_csv('results/data/benchmark_results.csv', index=False)
    print("\nBenchmark complete. Results saved to results/data/benchmark_results.csv")

    # Show summary table
    print("\nSummary (mean expansions):")
    print(df.groupby(['heuristic', 'grid_size'])['expansions_mean'].mean().unstack())


if __name__ == "__main__":
    benchmark_mazes()
