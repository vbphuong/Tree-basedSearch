from collections import deque
from .problem import Node
from .priority_queue import PriorityQueue

def breadth_first_search(problem):
    frontier = deque([Node(problem.initial)])
    explored = set()

    while frontier:
        node = frontier.popleft()
        if problem.goal_test(node.state):
            return node

        explored.add(node.state)
        for child in node.expand(problem):
            if child.state not in explored:
                frontier.append(child)
    return None

def depth_first_tree_search(problem):
    frontier = [Node(problem.initial)] 
    explored = set()

    while frontier:
        node = frontier.pop()
        if problem.goal_test(node.state):
            return node

        explored.add(node.state)
        for child in reversed(node.expand(problem)):
            if child.state not in explored:
                frontier.append(child)
    return None

def dijkstra_search(problem):
    # Initialize frontier with the starting node (priority = path_cost)
    frontier = PriorityQueue()
    frontier.append(Node(problem.initial), 0)
    # Keep track of explored states
    explored = set()
    # Dictionary to track the best cost to reach each state
    best_cost = {problem.initial: 0}

    while frontier:
        # Get the node with minimum path cost
        node = frontier.pop()
        # Check if we reached the goal
        if problem.goal_test(node.state):
            return node
        # Mark this state as explored
        explored.add(node.state)
        # Expand the node and examine all children
        for child in node.expand(problem):
            # If not explored and either not in frontier or found a better path
            if child.state not in explored:
                if child.state not in best_cost or child.path_cost < best_cost[child.state]:
                    # Update the best cost for this state
                    best_cost[child.state] = child.path_cost
                    # Add to frontier with priority equal to path cost
                    frontier.append(child, child.path_cost)
    
    return None

def iterative_deepening_search(problem):
    def depth_limited_search(node, problem, limit):
        if problem.goal_test(node.state):
            return node
        if limit == 0:
            return None
        
        for child in node.expand(problem):
            result = depth_limited_search(child, problem, limit - 1)
            if result is not None:
                return result
        return None

    depth = 0
    while True:
        result = depth_limited_search(Node(problem.initial), problem, depth)
        if result is not None:
            return result
        depth += 1

# def uniform_cost_search(problem):
#     frontier = PriorityQueue()
#     frontier.append(Node(problem.initial), 0)
#     explored = set()

#     while frontier:
#         node = frontier.pop()
#         if problem.goal_test(node.state):
#             return node

#         explored.add(node.state)
#         for child in node.expand(problem):
#             if child.state not in explored:
#                 frontier.append(child, child.path_cost)
#     return None