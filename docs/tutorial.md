# Tutorial: Heuristic Search Lab

## What is A*?

A* is a pathfinding algorithm that finds the shortest path from a start node to a goal node.
It uses a heuristic function h(n) to estimate the remaining cost from any node to the goal,
making it smarter than simple Dijkstra's algorithm.

## Heuristics Explained

- **Zero**: h(n) = 0. A* becomes Dijkstra. Explores everything.
- **Manhattan**: |x1-x2| + |y1-y2|. Best for 4-directional grids.
- **Euclidean**: sqrt((x1-x2)^2 + (y1-y2)^2). Straight-line distance.
- **Chebyshev**: max(|x1-x2|, |y1-y2|). Good for 8-directional movement.

## Running Your First Experiment

```python
from src.grid_world import GridWorld
from src.a_star import a_star
from src.heuristics import heuristic_manhattan

world = GridWorld.create_maze('default', 10)
path, expansions, cost = a_star(world, (0,0), (9,9), heuristic_manhattan)
print(f"Path cost: {cost}, Nodes expanded: {expansions}")
world.visualize(path=path, start=(0,0), goal=(9,9))
```

## Key Concepts

- **Admissibility**: A heuristic is admissible if it never overestimates the true cost.
- **Consistency**: h(n) <= cost(n, n') + h(n') for all neighbors n'.
- **Optimality**: A* with an admissible heuristic always finds the optimal path.
