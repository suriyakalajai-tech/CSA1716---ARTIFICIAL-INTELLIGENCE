# ============================================================
# CSA1716 - ARTIFICIAL INTELLIGENCE LABORATORY
# PYTHON EXPERIMENTS 1 TO 5
#
# Run this file to see the menu. Select an experiment number.
# ============================================================

from collections import deque
from itertools import permutations


# ============================================================
# EXPERIMENT 1: 8-PUZZLE PROBLEM (BREADTH-FIRST SEARCH)
# ============================================================

def experiment_1():
    def solve_puzzle(start, goal):
        queue = deque([(start, [])])
        visited = {start}

        moves = {"Up": -3, "Down": 3, "Left": -1, "Right": 1}

        while queue:
            state, path = queue.popleft()

            if state == goal:
                return path + [state]

            zero = state.index(0)
            row, col = divmod(zero, 3)

            for move, change in moves.items():
                new_pos = zero + change

                if move == "Up" and row == 0:
                    continue
                if move == "Down" and row == 2:
                    continue
                if move == "Left" and col == 0:
                    continue
                if move == "Right" and col == 2:
                    continue

                new_state = list(state)
                new_state[zero], new_state[new_pos] = (
                    new_state[new_pos], new_state[zero]
                )
                new_state = tuple(new_state)

                if new_state not in visited:
                    visited.add(new_state)
                    queue.append((new_state, path + [state]))

        return None

    start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
    goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)

    solution = solve_puzzle(start, goal)

    if solution:
        print("8-Puzzle Solution:")
        for step, state in enumerate(solution):
            print("\nStep", step)
            for i in range(0, 9, 3):
                print(state[i:i + 3])
        print("\nGoal Reached!")
    else:
        print("No solution found.")


# ============================================================
# EXPERIMENT 2: 8-QUEEN PROBLEM (BACKTRACKING)
# ============================================================

def experiment_2():
    n = 8
    board = [-1] * n

    def is_safe(row, col):
        for previous_row in range(row):
            previous_col = board[previous_row]

            if previous_col == col:
                return False

            if abs(previous_col - col) == abs(previous_row - row):
                return False

        return True

    def solve(row):
        if row == n:
            return True

        for col in range(n):
            if is_safe(row, col):
                board[row] = col

                if solve(row + 1):
                    return True

                board[row] = -1

        return False

    if solve(0):
        print("8-Queen Solution:\n")
        for row in range(n):
            for col in range(n):
                print("Q" if board[row] == col else ".", end=" ")
            print()
        print("\nSolution found successfully!")
    else:
        print("No solution found.")


# ============================================================
# EXPERIMENT 3: WATER JUG PROBLEM (BREADTH-FIRST SEARCH)
# ============================================================

def experiment_3():
    def water_jug(capacity_a, capacity_b, target):
        start = (0, 0)
        queue = deque([(start, [start])])
        visited = {start}

        while queue:
            (a, b), path = queue.popleft()

            if a == target or b == target:
                return path

            possible_states = [
                (capacity_a, b),  # Fill jug A
                (a, capacity_b),  # Fill jug B
                (0, b),           # Empty jug A
                (a, 0),           # Empty jug B
                (a - min(a, capacity_b - b),
                 b + min(a, capacity_b - b)),  # Pour A into B
                (a + min(b, capacity_a - a),
                 b - min(b, capacity_a - a))   # Pour B into A
            ]

            for state in possible_states:
                if state not in visited:
                    visited.add(state)
                    queue.append((state, path + [state]))

        return None

    capacity_a = 4
    capacity_b = 3
    target = 2

    solution = water_jug(capacity_a, capacity_b, target)

    if solution:
        print("Water Jug Solution:")
        for step, state in enumerate(solution):
            print("Step", step, ":", state)
        print("\nTarget achieved!")
    else:
        print("No solution found.")


# ============================================================
# EXPERIMENT 4: CRYPT-ARITHMETIC PROBLEM
# SEND + MORE = MONEY
# ============================================================

def experiment_4():
    letters = "SENDMORY"

    for digits in permutations(range(10), len(letters)):
        values = dict(zip(letters, digits))

        if values["S"] == 0 or values["M"] == 0:
            continue

        send = (values["S"] * 1000 + values["E"] * 100
                + values["N"] * 10 + values["D"])

        more = (values["M"] * 1000 + values["O"] * 100
                + values["R"] * 10 + values["E"])

        money = (values["M"] * 10000 + values["O"] * 1000
                 + values["N"] * 100 + values["E"] * 10
                 + values["Y"])

        if send + more == money:
            print("Crypt-Arithmetic Solution:")
            print("SEND  =", send)
            print("MORE  =", more)
            print("MONEY =", money)
            print("\nVerified:")
            print(send, "+", more, "=", money)
            return

    print("No solution found.")


# ============================================================
# EXPERIMENT 5: MISSIONARIES AND CANNIBALS (BFS)
# ============================================================

def experiment_5():
    def is_valid(m, c):
        if m < 0 or c < 0 or m > 3 or c > 3:
            return False

        # Left bank safety condition
        if m > 0 and c > m:
            return False

        # Right bank safety condition
        right_m = 3 - m
        right_c = 3 - c

        if right_m > 0 and right_c > right_m:
            return False

        return True

    def solve():
        start = (3, 3, 1)  # (missionaries, cannibals, boat on left)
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

                new_m, new_c, new_boat = new_state

                if is_valid(new_m, new_c) and new_state not in visited:
                    visited.add(new_state)
                    queue.append((new_state, path + [new_state]))

        return None

    solution = solve()

    if solution:
        print("Missionaries and Cannibals Solution:")
        for step, (m, c, boat) in enumerate(solution):
            side = "Left Bank" if boat == 1 else "Right Bank"
            print(
                "Step", step,
                "| Left Bank: M =", m,
                "C =", c,
                "| Boat:", side
            )
        print("\nAll crossed safely!")
    else:
        print("No solution found.")


# ============================================================
# MAIN MENU
# ============================================================

def main():
    while True:
        print("\n========================================")
        print("   ARTIFICIAL INTELLIGENCE EXPERIMENTS")
        print("========================================")
        print("1. Experiment 1 - 8-Puzzle Problem")
        print("2. Experiment 2 - 8-Queen Problem")
        print("3. Experiment 3 - Water Jug Problem")
        print("4. Experiment 4 - Crypt-Arithmetic Problem")
        print("5. Experiment 5 - Missionaries and Cannibals")
        print("0. Exit")
        print("========================================")

        choice = input("Enter experiment number: ").strip()

        if choice == "1":
            experiment_1()
        elif choice == "2":
            experiment_2()
        elif choice == "3":
            experiment_3()
        elif choice == "4":
            experiment_4()
        elif choice == "5":
            experiment_5()
        elif choice == "0":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please enter a number from 0 to 5.")


if __name__ == "__main__":
    main()
