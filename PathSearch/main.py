from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict, List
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
from problems.pathfinder import PathFinder
from problems.h_for_path import h_pathfinder

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ===== Request Schema =====

class Edge(BaseModel):
    from_node: int
    to: int
    cost: int
    oneWay: bool

class SolveRequest(BaseModel):
    nodes: Dict[str, List[int]]
    edges: List[Edge]
    origin: int
    destinations: List[int]
    method: str


# ===== API Endpoint =====

@app.get("/")
def root():
    return {"status": "ok"}


@app.post("/solve")
def solve(data: SolveRequest):

    # Convert nodes
    coords = {int(k): tuple(v) for k, v in data.nodes.items()}

    # Convert edges
    graph = {}

    for e in data.edges:
        graph.setdefault(e.from_node, {})[e.to] = e.cost

        if not e.oneWay:
            graph.setdefault(e.to, {})[e.from_node] = e.cost

    problem = PathFinder(
        data.origin,
        data.destinations,
        graph,
        coords
    )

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

    key = data.method

    if key in search_methods:
        result = search_methods[key]()
    else:
        return {"error": "Unknown method"}

    if result is None:
        return {"path": None}

    return {
        "path": result.solution(),
        "cost": result.path_cost,
        "expanded": result.depth
    }
