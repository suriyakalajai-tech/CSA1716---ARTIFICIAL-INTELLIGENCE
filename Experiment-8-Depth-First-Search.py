"""Experiment 8: Depth-First Search (DFS)
Traverses a graph by exploring each branch before backtracking.
"""


def dfs(graph, start):
    visited = set()
    traversal = []

    def visit(vertex):
        visited.add(vertex)
        traversal.append(vertex)

        for neighbour in graph[vertex]:
            if neighbour not in visited:
                visit(neighbour)

    visit(start)
    return traversal


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"]
    }

    start_vertex = "A"
    print("Graph:", graph)
    print("Starting vertex:", start_vertex)
    print("DFS traversal:", " -> ".join(dfs(graph, start_vertex)))
