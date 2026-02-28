import math

def h_pathfinder(problem):
    goals = problem.goal
    coords = problem.coords

    def h(node):
        x1, y1 = coords[node.state]
        return min(
            math.hypot(x1 - coords[g][0], y1 - coords[g][1])
            for g in goals
        )

    return h