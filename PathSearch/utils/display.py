def show_result(title, result):
    print(title)
    if result:
        print("Path:", result.solution())
        print("Cost:", result.path_cost)
        print("Depth:", result.depth)
    else:
        print("No solution")
        
def visualize(problem, result):
    import matplotlib.pyplot as plt

    coords = problem.coords
    graph = problem.graph

    plt.figure()

    for a in graph:
        for b in graph[a]:
            x1, y1 = coords[a]
            x2, y2 = coords[b]
            plt.plot([x1, x2], [y1, y2], color='black', linewidth=1)

    for n, (x, y) in coords.items():
        plt.scatter(x, y, color='black')
        plt.text(x, y, str(n))

    if result:
        path = [problem.initial] + result.solution()

        for i in range(len(path) - 1):
            x1, y1 = coords[path[i]]
            x2, y2 = coords[path[i + 1]]
            plt.plot([x1, x2], [y1, y2], color='red', linewidth=4)

    plt.gca().set_aspect('equal', adjustable='box')
    plt.show()