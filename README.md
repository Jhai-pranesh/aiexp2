Algorithm (Step-by-Step)

Represent state as a tuple: (farmer, wolf, goat, cabbage)

Each can be "L" (left) or "R" (right).

Initial state = (L, L, L, L)

Goal state = (R, R, R, R)

Valid moves: Farmer crosses alone OR with one item.

Constraints: A state is invalid if

Wolf and goat alone together without farmer

Goat and cabbage alone together without farmer

Search (BFS/DFS): Explore states until goal is reached.

Track path: Keep visited states to avoid cycles.

