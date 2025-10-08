# 8 Queens Problem - Simple Backtracking

N = 8  # size of chessboard and number of queens

# Function to print the chessboard
def print_board(queens):
    for row in range(N):
        line = ""
        for col in range(N):
            if queens[row] == col:   # place queen in the correct column
                line += "Q "
            else:
                line += ". "
        print(line)
    print("\n")


# Function to check if placing queen is safe
def is_safe(queens, row, col):
    # check all previous rows where queens are already placed
    for r in range(row):
        c = queens[r]
        # 1. same column check
        if c == col:
            return False
        # 2. diagonal check
        if abs(c - col) == abs(r - row):
            return False
    return True


# Main backtracking function
def solve(row, queens):
    if row == N:   # if all queens are placed
        print("One solution:")
        print_board(queens)
        return True

    for col in range(N):   # try every column in this row
        if is_safe(queens, row, col):   # check if safe
            queens[row] = col           # place queen
            solve(row + 1, queens)      # move to next row
            queens[row] = -1            # backtrack (remove queen)

    return True
# Initialize board (-1 means no queen placed yet in that row)
queens = [-1] * N

# Start solving from row 0
solve(0, queens)
