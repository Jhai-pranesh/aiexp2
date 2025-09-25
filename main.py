# Farmer, Wolf, Goat, Cabbage Puzzle Solver

from collections import deque

# Check if state is safe
def is_safe(state):
    farmer, wolf, goat, cabbage = state
    # If farmer not with goat and wolf is with goat -> unsafe
    if farmer != goat and wolf == goat:
        return False
    # If farmer not with goat and goat is with cabbage -> unsafe
    if farmer != goat and goat == cabbage:
        return False
    return True

# Generate possible next states
def get_moves(state):
    farmer, wolf, goat, cabbage = state
    moves = []
    positions = [wolf, goat, cabbage]

    # Farmer moves alone
    new_farmer = "R" if farmer == "L" else "L"
    moves.append((new_farmer, wolf, goat, cabbage))

    # Farmer takes wolf/goat/cabbage
    for i, item in enumerate(["wolf", "goat", "cabbage"]):
        if positions[i] == farmer:  # can only take if same side
            new_pos = "R" if farmer == "L" else "L"
            if item == "wolf":
                moves.append((new_pos, new_pos, goat, cabbage))
            elif item == "goat":
                moves.append((new_pos, wolf, new_pos, cabbage))
            elif item == "cabbage":
                moves.append((new_pos, wolf, goat, new_pos))

    return [m for m in moves if is_safe(m)]

# BFS to find solution
def solve():
    start = ("L", "L", "L", "L")
    goal = ("R", "R", "R", "R")
    queue = deque([(start, [start])])
    visited = set()

    while queue:
        state, path = queue.popleft()
        if state == goal:
            return path
        if state in visited:
            continue
        visited.add(state)
        for move in get_moves(state):
            queue.append((move, path + [move]))
    return None

# Run solver
solution = solve()

# Print solution
print("Solution steps (Farmer, Wolf, Goat, Cabbage):")
for step in solution:
    print(step)
