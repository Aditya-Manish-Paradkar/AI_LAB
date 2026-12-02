# Lab-3 : Solve the 8-puzzle using DFS and IDDFS
# node = {position h, position v}  ("*" is the empty position)

START = [[0, 1, 2],
         [4, 6, 9],
         [3, 5, 8]]

TARGET = [[1, 6, 2],
          [0, 4, 9],
          [3, 5, 8]]

# goals in the form (tile no, row, column)
GOALS = [(1, 0, 0), (6, 0, 1)]

MOVES = [(-1, 0), (1, 0), (0, -1), (0, 1)]       # up, down, left, right


def show(state):
    for row in state:
        print("[" + ", ".join("*" if x == 0 else str(x) for x in row) + "]")


def key(state):
    return tuple(tuple(r) for r in state)


def neighbours(state):
    """Empty position (0) swaps with its vertical / horizontal neighbour."""
    for r in range(3):
        for c in range(3):
            if state[r][c] == 0:
                br, bc = r, c
    for dr, dc in MOVES:
        nr, nc = br + dr, bc + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            new = [row[:] for row in state]
            new[br][bc], new[nr][nc] = new[nr][nc], 0
            yield new


def dfs(state, limit, path, seen):
    """Depth-first search with a depth limit; returns the list of states."""
    if state == TARGET:
        return path
    if limit == 0:
        return None
    for nxt in neighbours(state):
        if key(nxt) in seen:
            continue
        seen.add(key(nxt))
        res = dfs(nxt, limit - 1, path + [nxt], seen)
        seen.discard(key(nxt))
        if res:
            return res
    return None


def iddfs(state):
    """Iterative deepening: run DFS with limit 0,1,2,... until solved."""
    limit = 0
    while True:
        res = dfs(state, limit, [state], {key(state)})
        if res:
            return res
        limit += 1


print("Initial:")
show(START)
print()
print("Start execution")
print("No, row, column")

# ---------------- DFS ----------------
path = dfs(START, 9, [START], {key(START)})
for tile, r, c in GOALS:
    if path[-1][r][c] == tile:
        print(f"Goal : {tile},{r},{c}")
print("Goal : DONE")
print(f"In {len(path) - 1} steps")
show(path[-1])

# ---------------- IDDFS ----------------
print()
path = iddfs(START)
print(f"IDDFS (extra) : in {len(path) - 1} steps")
show(path[-1])
