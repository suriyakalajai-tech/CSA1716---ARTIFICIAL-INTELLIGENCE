from collections import deque

def solve_8_puzzle(start, goal):
    start = tuple(start)
    goal = tuple(goal)
    queue = deque([start])
    parent = {start: None}

    while queue:
        state = queue.popleft()
        if state == goal:
            path = []
            while state is not None:
                path.append(state)
                state = parent[state]
            return path[::-1]

        blank = state.index(0)
        row, col = divmod(blank, 3)
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = row + dr, col + dc
            if 0 <= nr < 3 and 0 <= nc < 3:
                new_blank = nr * 3 + nc
                board = list(state)
                board[blank], board[new_blank] = board[new_blank], board[blank]
                next_state = tuple(board)
                if next_state not in parent:
                    parent[next_state] = state
                    queue.append(next_state)
    return None

def display(state):
    for i in range(0, 9, 3):
        print(" ".join("_" if n == 0 else str(n) for n in state[i:i+3]))

if __name__ == "__main__":
    initial = (1, 2, 3, 4, 0, 6, 7, 5, 8)
    goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)
    solution = solve_8_puzzle(initial, goal)
    print("8-PUZZLE SOLUTION")
    print("Initial state:")
    display(initial)
    if solution:
        print(f"\nSolution found in {len(solution)-1} moves:")
        for step, state in enumerate(solution):
            print(f"\nStep {step}:")
            display(state)
    else:
        print("No solution found.")
