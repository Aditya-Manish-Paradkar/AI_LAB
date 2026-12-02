# Lab-4 : (a) A* algorithm on the 8-puzzle   (b) Hill climbing on N-Queens
import heapq

# =====================================================================
# (a) A*   ->   f(n) = g(n) + h(n)   (we always expand the minimum f)
# =====================================================================
START = ((1, 2, 3),
         (4, 0, 6),
         (7, 5, 8))
END = ((1, 2, 3),
       (4, 5, 6),
       (7, 8, 0))


def show(state):
    for row in state:
        print(list(row))


def manhattan(state):                       # h(n)
    total = 0
    for r in range(3):
        for c in range(3):
            v = state[r][c]
            if v:
                gr, gc = divmod(v - 1, 3)
                total += abs(r - gr) + abs(c - gc)
    return total


def neighbours(state):
    for r in range(3):
        for c in range(3):
            if state[r][c] == 0:
                br, bc = r, c
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        nr, nc = br + dr, bc + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            g = [list(x) for x in state]
            g[br][bc], g[nr][nc] = g[nr][nc], 0
            yield tuple(tuple(x) for x in g)


def a_star(start, goal):
    # heap items: (f, g, counter, state, path)
    heap = [(manhattan(start), 0, 0, start, [start])]
    best_g = {start: 0}
    counter = 1
    while heap:
        f, g, _, state, path = heapq.heappop(heap)      # minimum f(n)
        if state == goal:
            return path
        for nxt in neighbours(state):
            ng = g + 1
            if nxt not in best_g or ng < best_g[nxt]:
                best_g[nxt] = ng
                heapq.heappush(heap, (ng + manhattan(nxt), ng, counter, nxt, path + [nxt]))
                counter += 1
    return None


print("A* - 8 puzzle")
print("Start =")
show(START)
solution = a_star(START, END)
for step, state in enumerate(solution[1:], 1):
    print(f"Step {step}:")
    show(state)
print("End =")
show(END)

# =====================================================================
# (b) Hill climbing with N-Queens   (state[row] = column of that queen)
# =====================================================================
N = 4


def h(state):
    """Sum, over every queen, of the queens that attack it
       (4 queens in one column -> 3+3+3+3 = 12)."""
    total = 0
    for i in range(N):
        for j in range(N):
            if i != j and (state[i] == state[j] or abs(state[i] - state[j]) == abs(i - j)):
                total += 1
    return total


def hill_climbing(state):
    while True:
        current = h(state)
        best, best_h = state, current
        for r in range(N):                       # move a queen inside its row
            for c in range(N):
                if c != state[r]:
                    nxt = state[:]
                    nxt[r] = c
                    v = h(nxt)
                    if v < best_h or (v == best_h and best_h < current):
                        best, best_h = nxt, v    # keep the least h(n)
        if best_h >= current:                    # no better neighbour
            return state
        state = best


def board(state, mark_attacked=False):
    for r in range(N):
        row = []
        for c in range(N):
            if state[r] == c:
                row.append("Q")
            elif mark_attacked:
                row.append("X")
            else:
                row.append("0")
        print("[" + ", ".join(row) + "]")


print()
print("Hill climbing - 4 Queens")
initial = [0, 0, 0, 0]
board(initial)
print("h(n) =", h(initial))
print()
print("Output:")
solution = hill_climbing(initial)
print("Sol =", [c + 1 for c in solution])
print("H =", h(solution))
board(solution, mark_attacked=True)
