from .priority_queue import PriorityQueue
from .problem import Node

def greedy_best_first_search(problem, h):
    frontier = PriorityQueue()
    frontier.append(Node(problem.initial), h(Node(problem.initial)))
    explored = set()

    while frontier:
        node = frontier.pop()
        if problem.goal_test(node.state):
            return node

        explored.add(node.state)
        for child in node.expand(problem):
            if child.state not in explored:
                frontier.append(child, h(child))
    return None

def astar_search(problem, h):
    frontier = PriorityQueue()
    frontier.append(Node(problem.initial), h(Node(problem.initial)))
    explored = set()

    while frontier:
        node = frontier.pop()
        if problem.goal_test(node.state):
            return node

        explored.add(node.state)
        for child in node.expand(problem):
            if child.state not in explored:
                f = child.path_cost + h(child)
                frontier.append(child, f)
    return None

def iterative_deepening_astar_search(problem, h):
    def search(path, threshold):
        node = path[-1]
        f = node.path_cost + h(node)

        if f > threshold:
            return f
        if problem.goal_test(node.state):
            return node
        minimum = float('inf')
        path_states = {n.state for n in path}
        for child in node.expand(problem):
            if child.state not in path_states:
                result = search(path + [child], threshold)
                if isinstance(result, Node):
                    return result
                minimum = min(minimum, result)
        return minimum

    start = Node(problem.initial)
    threshold = h(start)
    while True:
        result = search([start], threshold)
        if isinstance(result, Node):
            return result
        if result == float('inf'):
            return None
        threshold = result