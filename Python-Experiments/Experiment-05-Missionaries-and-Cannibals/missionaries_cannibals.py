from collections import deque

TOTAL_M, TOTAL_C = 3, 3
BOAT_LOADS = ((1, 0), (2, 0), (0, 1), (0, 2), (1, 1))

def valid(m_left, c_left):
    m_right = TOTAL_M - m_left
    c_right = TOTAL_C - c_left
    if not (0 <= m_left <= TOTAL_M and 0 <= c_left <= TOTAL_C):
        return False
    left_safe = m_left == 0 or m_left >= c_left
    right_safe = m_right == 0 or m_right >= c_right
    return left_safe and right_safe

def solve():
    start = (3, 3, 0)  # 0 = left bank, 1 = right bank
    goal = (0, 0, 1)
    queue = deque([start])
    parent = {start: (None, "Start")}

    while queue:
        state = queue.popleft()
        if state == goal:
            path = []
            while state is not None:
                previous, action = parent[state]
                path.append((state, action))
                state = previous
            return path[::-1]

        m_left, c_left, boat = state
        for m, c in BOAT_LOADS:
            if boat == 0:
                next_state = (m_left - m, c_left - c, 1)
                direction = "Left -> Right"
            else:
                next_state = (m_left + m, c_left + c, 0)
                direction = "Right -> Left"

            if valid(next_state[0], next_state[1]) and next_state not in parent:
                action = f"Move {m} missionary(s), {c} cannibal(s): {direction}"
                parent[next_state] = (state, action)
                queue.append(next_state)
    return None

if __name__ == "__main__":
    solution = solve()
    print("MISSIONARIES AND CANNIBALS")
    if solution:
        for step, (state, action) in enumerate(solution):
            m_left, c_left, boat = state
            m_right = 3 - m_left
            c_right = 3 - c_left
            side = "Left" if boat == 0 else "Right"
            print(f"Step {step}: {action}")
            print(f"        Left bank: M={m_left}, C={c_left} | "
                  f"Right bank: M={m_right}, C={c_right} | Boat: {side}")
        print("\nAll missionaries and cannibals crossed safely.")
    else:
        print("No valid solution found.")
