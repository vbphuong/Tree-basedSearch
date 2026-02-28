"""
Visualize all test cases with all search methods.
Generates a grid image per test case (one subplot per method)
showing the graph, edges, and the solution path highlighted in red.
"""

import os
import sys
import glob
import math
import matplotlib
matplotlib.use("Agg")  # Non-interactive backend
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

# Add project root to path
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, PROJECT_ROOT)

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
from core.problem import Node as _Node
from utils.loaders import load_pathfinder
from problems.h_for_path import h_pathfinder

METHODS = {
    "BFS": lambda problem, h: breadth_first_search(problem),
    "DFS": lambda problem, h: depth_first_tree_search(problem),
    "GBFS": lambda problem, h: greedy_best_first_search(problem, h),
    "A*": lambda problem, h: astar_search(problem, h),
    "DIJK": lambda problem, h: dijkstra_search(problem),
    "IDA*": lambda problem, h: iterative_deepening_astar_search(problem, h),
    # "IDDFS": lambda problem, h: iterative_deepening_search(problem),
}

TESTS_DIR = os.path.join(PROJECT_ROOT, "tests")
OUTPUT_DIR = os.path.join(PROJECT_ROOT, "visualizations")


def count_nodes_wrapper():
    """Wrap Node.__init__ to count node creations, returns a counter dict."""
    counter = {"count": 0}
    original_init = _Node.__init__.__wrapped__ if hasattr(_Node.__init__, '__wrapped__') else _Node.__init__

    def counting_init(self, *args, **kwargs):
        counter["count"] += 1
        original_init(self, *args, **kwargs)

    counting_init.__wrapped__ = original_init
    return counter, counting_init, original_init


def draw_graph(ax, problem, result, method_name, node_count):
    """Draw the graph with the solution path highlighted."""
    coords = problem.coords
    graph = problem.graph
    origin = problem.initial
    goals = problem.goal

    # Draw all edges (gray)
    for a in graph:
        for b in graph[a]:
            if a in coords and b in coords:
                x1, y1 = coords[a]
                x2, y2 = coords[b]

                # Draw arrow for directed edge
                dx, dy = x2 - x1, y2 - y1
                ax.annotate("",
                    xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(
                        arrowstyle="-|>",
                        color="#CCCCCC",
                        lw=1.2,
                        connectionstyle="arc3,rad=0.05"
                    )
                )

                # Edge cost label
                mx, my = (x1 + x2) / 2, (y1 + y2) / 2
                cost = graph[a][b]
                ax.text(mx, my, str(cost), fontsize=6, color="#999999",
                        ha='center', va='center',
                        bbox=dict(boxstyle='round,pad=0.15', facecolor='white', edgecolor='none', alpha=0.7))

    # Draw solution path (red, thick)
    path_edges = []
    path_cost = 0
    if result is not None:
        path = [origin] + result.solution()
        path_cost = result.path_cost
        for i in range(len(path) - 1):
            a, b = path[i], path[i + 1]
            path_edges.append((a, b))
            if a in coords and b in coords:
                x1, y1 = coords[a]
                x2, y2 = coords[b]
                ax.annotate("",
                    xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(
                        arrowstyle="-|>",
                        color="#E74C3C",
                        lw=3,
                        connectionstyle="arc3,rad=0.05"
                    )
                )

    # Draw nodes
    for n, (x, y) in coords.items():
        if n == origin:
            color = "#3498DB"   # Blue for origin
            edge_color = "#2C3E50"
            size = 400
        elif n in goals:
            color = "#2ECC71"   # Green for goal
            edge_color = "#27AE60"
            size = 400
        elif result is not None and n in ([origin] + result.solution()):
            color = "#E74C3C"   # Red for nodes on path
            edge_color = "#C0392B"
            size = 350
        else:
            color = "#ECF0F1"   # Light gray for other nodes
            edge_color = "#BDC3C7"
            size = 300

        ax.scatter(x, y, s=size, c=color, edgecolors=edge_color, linewidths=1.5, zorder=5)
        ax.text(x, y, str(n), fontsize=9, fontweight='bold', ha='center', va='center', zorder=6)

    # Title with result info
    if result is None:
        title = f"{method_name}  |  No solution"
    else:
        goal_node = result.state
        path_str = " -> ".join(str(n) for n in [origin] + result.solution())
        title = f"{method_name}  |  Goal: {goal_node}  |  Nodes: {node_count}  |  Cost: {path_cost}\n{path_str}"

    ax.set_title(title, fontsize=9, fontweight='bold', pad=8)
    ax.set_aspect('equal', adjustable='datalim')
    ax.margins(0.15)
    ax.grid(True, alpha=0.2)
    ax.tick_params(labelsize=7)


def visualize_test(test_file, output_dir):
    """Generate a 3x2 grid of visualizations for one test file."""
    test_name = os.path.splitext(os.path.basename(test_file))[0]

    fig, axes_raw = plt.subplots(2, 3, figsize=(18, 10))
    axes = np.asarray(axes_raw)
    fig.suptitle(test_name.replace("_", " ").title(), fontsize=14, fontweight='bold', y=0.99)

    for idx, (method_name, method_fn) in enumerate(METHODS.items()):
        ax = axes[idx // 3][idx % 3]

        # Reload problem fresh for each method (to reset state)
        problem = load_pathfinder(test_file)
        h = h_pathfinder(problem)

        # Count nodes
        counter, counting_init, original_init = count_nodes_wrapper()
        _Node.__init__ = counting_init

        try:
            result = method_fn(problem, h)
        except Exception as e:
            result = None
            print(f"  ERROR: {method_name} on {test_name}: {e}")

        _Node.__init__ = original_init
        node_count = counter["count"]

        draw_graph(ax, problem, result, method_name, node_count)

    # Add legend
    legend_elements = [
        mpatches.Patch(facecolor='#3498DB', edgecolor='#2C3E50', label='Origin'),
        mpatches.Patch(facecolor='#2ECC71', edgecolor='#27AE60', label='Goal(s)'),
        mpatches.Patch(facecolor='#E74C3C', edgecolor='#C0392B', label='Solution Path'),
        mpatches.Patch(facecolor='#ECF0F1', edgecolor='#BDC3C7', label='Other Node'),
    ]
    fig.legend(handles=legend_elements, loc='lower center', ncol=4, fontsize=9,
               frameon=True, fancybox=True, shadow=True)

    plt.tight_layout(rect=[0, 0.03, 1, 0.97], h_pad=1.5, w_pad=1.0)

    output_path = os.path.join(output_dir, f"{test_name}.png")
    fig.savefig(output_path, dpi=150, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print(f"  Saved: {output_path}")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    test_files = sorted(glob.glob(os.path.join(TESTS_DIR, "test_*.txt")))
    if not test_files:
        print("No test files found!")
        sys.exit(1)

    print(f"Generating visualizations for {len(test_files)} test cases...")
    print(f"Output directory: {OUTPUT_DIR}")
    print()

    for test_file in test_files:
        test_name = os.path.basename(test_file)
        print(f"Processing: {test_name}")
        visualize_test(test_file, OUTPUT_DIR)

    print(f"\nDone! {len(test_files)} visualization images saved to {OUTPUT_DIR}/")


if __name__ == "__main__":
    main()
