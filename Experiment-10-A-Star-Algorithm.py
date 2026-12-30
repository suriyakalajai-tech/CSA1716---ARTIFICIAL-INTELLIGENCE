"""Experiment 10: A* Search Algorithm
Finds a least-cost path using f(n) = g(n) + h(n).
"""

import heapq


def a_star(graph, heuristic, start, goal):
    priority_queue = [(heuristic[start], 0, start, [start])]
    best_cost = {start: 0}

    while priority_queue:
        estimated_total, cost_so_far, current, path = heapq.heappop(priority_queue)

        if current == goal:
            return path, cost_so_far

        if cost_so_far > best_cost.get(current, float("inf")):
            continue

        for neighbour, edge_cost in graph[current].items():
            new_cost = cost_so_far + edge_cost

            if new_cost < best_cost.get(neighbour, float("inf")):
                best_cost[neighbour] = new_cost
                estimated_total = new_cost + heuristic[neighbour]
                heapq.heappush(
                    priority_queue,
                    (estimated_total, new_cost, neighbour, path + [neighbour])
                )

    return None, float("inf")


if __name__ == "__main__":
    graph = {
        "A": {"B": 1, "C": 3},
        "B": {"A": 1, "D": 3, "E": 5},
        "C": {"A": 3, "D": 1},
        "D": {"B": 3, "C": 1, "E": 2},
        "E": {"B": 5, "D": 2}
    }

    # Estimated remaining cost from each node to goal E.
    heuristic = {
        "A": 5,
        "B": 4,
        "C": 3,
        "D": 2,
        "E": 0
    }

    path, cost = a_star(graph, heuristic, "A", "E")

    if path:
        print("A* path:", " -> ".join(path))
        print("Total path cost:", cost)
    else:
        print("No path exists.")
