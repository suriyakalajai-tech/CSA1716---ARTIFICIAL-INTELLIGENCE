from collections import deque

def is_valid(m, c):
    if m < 0 or c < 0 or m > 3 or c > 3:
        return False
    if m > 0 and c > m:
        return False
    right_m, right_c = 3 - m, 3 - c
    if right_m > 0 and right_c > right_m:
        return False
    return True

def solve():
    start = (3, 3, 1)  # missionaries, cannibals, boat on left
    goal = (0, 0, 0)
    moves = [(1, 0), (2, 0), (0, 1), (0, 2), (1, 1)]
    queue = deque([(start, [start])])
    visited = {start}

    while queue:
        state, path = queue.popleft()
        if state == goal:
            return path
        m, c, boat = state

        for dm, dc in moves:
            if boat == 1:
                new_state = (m - dm, c - dc, 0)
            else:
                new_state = (m + dm, c + dc, 1)

            if is_valid(new_state[0], new_state[1]) and new_state not in visited:
                visited.add(new_state)
                queue.append((new_state, path + [new_state]))
    return None

print("EXPERIMENT 5: MISSIONARIES AND CANNIBALS")
solution = solve()
if solution:
    for step, (m, c, boat) in enumerate(solution):
        side = "Left Bank" if boat == 1 else "Right Bank"
        print(f"Step {step}: Left Bank M={m}, C={c} | Boat: {side}")
    print("\nAll crossed safely!")
else:
    print("No solution found.")