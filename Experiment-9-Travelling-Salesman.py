"""Experiment 9: Travelling Salesman Problem (TSP)
Finds the minimum-cost tour by checking every possible city order.
This exact brute-force method is suitable for a small number of cities.
"""

from itertools import permutations


def travelling_salesman(distance, start):
    cities = [city for city in distance if city != start]
    best_route = None
    minimum_cost = float("inf")

    for order in permutations(cities):
        route = (start,) + order + (start,)
        cost = sum(
            distance[route[i]][route[i + 1]]
            for i in range(len(route) - 1)
        )

        if cost < minimum_cost:
            minimum_cost = cost
            best_route = route

    return best_route, minimum_cost


if __name__ == "__main__":
    distance = {
        "A": {"A": 0, "B": 10, "C": 15, "D": 20},
        "B": {"A": 10, "B": 0, "C": 35, "D": 25},
        "C": {"A": 15, "B": 35, "C": 0, "D": 30},
        "D": {"A": 20, "B": 25, "C": 30, "D": 0}
    }

    route, cost = travelling_salesman(distance, "A")
    print("Minimum-cost tour:", " -> ".join(route))
    print("Minimum tour cost:", cost)
