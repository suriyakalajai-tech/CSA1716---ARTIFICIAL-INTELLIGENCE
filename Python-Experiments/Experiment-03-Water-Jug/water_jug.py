from collections import deque

def solve_water_jug(cap_a, cap_b, target):
    start = (0, 0)
    queue = deque([start])
    parent = {start: (None, "Start with both jugs empty")}

    while queue:
        a, b = queue.popleft()
        if a == target or b == target:
            path = []
            state = (a, b)
            while state is not None:
                previous, action = parent[state]
                path.append((state, action))
                state = previous
            return path[::-1]

        amount = min(a, cap_b - b)
        states = [
            ((cap_a, b), "Fill Jug A"),
            ((a, cap_b), "Fill Jug B"),
            ((0, b), "Empty Jug A"),
            ((a, 0), "Empty Jug B"),
            ((a - amount, b + amount), "Pour Jug A into Jug B"),
        ]
        amount = min(b, cap_a - a)
        states.append(((a + amount, b - amount), "Pour Jug B into Jug A"))

        for next_state, action in states:
            if next_state not in parent:
                parent[next_state] = ((a, b), action)
                queue.append(next_state)
    return None

if __name__ == "__main__":
    capacity_a, capacity_b, target = 4, 3, 2
    solution = solve_water_jug(capacity_a, capacity_b, target)
    print("WATER JUG PROBLEM")
    print(f"Jug capacities: A={capacity_a} litres, B={capacity_b} litres")
    print(f"Target amount: {target} litres\n")
    if solution:
        for step, (state, action) in enumerate(solution):
            print(f"Step {step}: {action:<27} -> A={state[0]}, B={state[1]}")
        print("\nTarget amount obtained successfully.")
    else:
        print("Target amount cannot be reached.")
