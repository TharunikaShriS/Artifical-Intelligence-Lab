from collections import deque

# Print puzzle in 3x3 format
def print_puzzle(state):
    for i in range(0, 9, 3):
        print(state[i:i+3])
    print()

# Get all possible next states
def get_next_states(state):
    states = []
    blank = state.index("0")  # Find blank (0)

    # Moves allowed depending on blank position
    if blank not in [0,1,2]:  # can move up
        states.append(swap(state, blank, blank-3))
    if blank not in [6,7,8]:  # can move down
        states.append(swap(state, blank, blank+3))
    if blank not in [0,3,6]:  # can move left
        states.append(swap(state, blank, blank-1))
    if blank not in [2,5,8]:  # can move right
        states.append(swap(state, blank, blank+1))

    return states

# Swap helper
def swap(state, i, j):
    s = list(state)
    s[i], s[j] = s[j], s[i]
    return "".join(s)

# BFS to solve puzzle
def solve_puzzle(start, goal):
    visited = set()
    queue = deque([(start, [])])  # (state, path)

    while queue:
        state, path = queue.popleft()

        if state == goal:   # Goal reached
            return path + [state]

        if state in visited:
            continue

        visited.add(state)

        for next_state in get_next_states(state):
            queue.append((next_state, path + [state]))

    return None


# Example
start = "724506831"   # Start state
goal = "123456780"    # Goal state

print("Start State:")
print_puzzle(start)

solution = solve_puzzle(start, goal)

if solution:
    print("Steps to solve the puzzle:")
    for step in solution:
        print_puzzle(step)
else:
    print("No solution found!")
