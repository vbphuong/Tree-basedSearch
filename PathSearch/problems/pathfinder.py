from core.problem import Problem

class PathFinder(Problem):
    def __init__(self, initial, goals, graph, coords):
        super().__init__(initial, goals)
        self.graph = graph
        self.coords = coords
        
    def actions(self, state):
        return list(self.graph.get(state, {}).keys())
    
    def result(self, state, action):
        return action
    
    def goal_test(self, state):
        return state in self.goal
    
    def path_cost(self, cost, A, action, B):
        return cost + self.graph[A][B]