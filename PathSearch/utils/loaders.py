from problems.pathfinder import PathFinder

def load_pathfinder(filename):
    coords = {}
    graph = {}
    origin = None
    goals = []
    
    with open(filename) as f:
        mode = None
        for line in f:
            line = line.strip()
            if not line:
                continue
            
            if line == "Nodes:":
                mode = "nodes"; continue
            if line == "Edges:":
                mode = "edges"; continue
            if line == "Origin:":
                mode = "origin"; continue
            if line == "Destinations:":
                mode = "destination"; continue
                
            if mode == "nodes":
                k, v = line.split(":")
                x, y = v.strip()[1:-1].split(",")
                coords[int(k)] = (int(x), int(y))
                
            elif mode == "edges":
                edge, cost = line.split(":")
                a, b = edge.strip()[1:-1].split(",")
                a, b = int(a), int(b)
                graph.setdefault(a, {})[b] = int(cost)
                
            elif mode == "origin":
                origin = int(line)
                
            elif mode == "destination":
                goals = [int(x) for x in line.split(";")]
                
    return PathFinder(origin, goals, graph, coords)

