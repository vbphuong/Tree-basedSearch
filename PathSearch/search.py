import sys
import matplotlib.pyplot as plt

from core.search_uninformed import (
    breadth_first_search,
    depth_first_tree_search,
    dijkstra_search,
    iterative_deepening_search
)
from core.search_informed import (
    astar_search,
    greedy_best_first_search,
    iterative_deepening_astar_search
)
from utils.loaders import load_pathfinder
from core.problem import Node as _Node
from problems.h_for_path import h_pathfinder
from utils.display import visualize


NODE_COUNT = 0
_old_init = _Node.__init__

def _counting_init(self, *args, **kwargs):
    global NODE_COUNT
    NODE_COUNT += 1
    _old_init(self, *args, **kwargs)

_Node.__init__ = _counting_init

def main():
    if len(sys.argv) != 3:
        print("Usage: python search.py <filename> <method>")
        sys.exit(1)

    filename = sys.argv[1]
    method = sys.argv[2].lower()

    problem = load_pathfinder(filename)
    h = h_pathfinder(problem)

    search_methods = {
        "bfs": lambda: breadth_first_search(problem),
        "dfs": lambda: depth_first_tree_search(problem),
        "dijk": lambda: dijkstra_search(problem),
        "astar": lambda: astar_search(problem, h),
        "gbfs": lambda: greedy_best_first_search(problem, h),
        "ida": lambda: iterative_deepening_astar_search(problem, h),
        "iddfs": lambda: iterative_deepening_search(problem),
    }

    if method in search_methods:
        result = search_methods[method]()
    else:
        print("Unknown method")
        sys.exit(1)

    if result is None:
        print(f"{filename} {method}")
        print("No solution")
        return

    print(f"{filename} {method}")
    print(f"{result.state} {NODE_COUNT}")
    print(" ".join(map(str, result.solution())))

    visualize(problem, result)


if __name__ == "__main__":
    main()