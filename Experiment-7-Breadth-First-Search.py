"""Experiment 7: Breadth-First Search (BFS)
Traverses a graph level by level from a selected start vertex.
"""

from collections import deque


def bfs(graph, start):
    visited = {start}
    queue = deque([start])
    traversal = []

    while queue:
        vertex = queue.popleft()
        traversal.append(vertex)

        for neighbour in graph[vertex]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)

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
    print("BFS traversal:", " -> ".join(bfs(graph, start_vertex)))
