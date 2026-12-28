N = 8

def is_safe(positions, row, col):
    for previous_row, previous_col in enumerate(positions):
        if previous_col == col:
            return False
        if abs(previous_row - row) == abs(previous_col - col):
            return False
    return True

def solve_queens(row, positions):
    if row == N:
        return positions.copy()

    for col in range(N):
        if is_safe(positions, row, col):
            positions.append(col)
            answer = solve_queens(row + 1, positions)
            if answer is not None:
                return answer
            positions.pop()
    return None

def display(board):
    for queen_col in board:
        print(" ".join("Q" if col == queen_col else "." for col in range(N)))

if __name__ == "__main__":
    solution = solve_queens(0, [])
    print("8-QUEEN SOLUTION")
    if solution:
        display(solution)
        print("\nEight queens placed successfully.")
    else:
        print("No solution exists.")
