# Lab-5 : Simulated Annealing on N-Queens (N = 4)
# state[col] = row of the queen in that column ; P = e^(-dE / T) ; T = T * alpha
import math
import random

N = 4


def conflicts(state):
    """Number of attacking pairs of queens (this is E)."""
    n = 0
    for i in range(N):
        for j in range(i + 1, N):
            if state[i] == state[j] or abs(state[i] - state[j]) == j - i:
                n += 1
    return n


def simulated_annealing(T=10, alpha=0.95, T_min=0.01):
    state = [random.randrange(N) for _ in range(N)]   # random queens
    while T > T_min:                                  # reduce T slowly
        e_old = conflicts(state)
        if e_old == 0:
            return state
        new = state[:]
        col = random.randrange(N)
        row = random.randrange(N)
        new[col] = row                                    # move one queen
        dE = conflicts(new) - e_old
        if dE <= 0 or random.random() < math.exp(-dE / T):
            state = new
        T = T * alpha
    return state


def show_board(state):
    for r in range(N):
        row = ["Q" if state[c] == r else "X" for c in range(N)]
        print("[" + ", ".join(row) + "]")


# ---------------- code execution ----------------
random.seed(0)                       # fixed seed -> same output every run
sol = simulated_annealing()
print("Code execution:")
print("Sol =", [r + 1 for r in sol])
print("Conflicts =", conflicts(sol))
show_board(sol)
print()

# --------- one acceptance step, worked out like the notes ---------
random.seed(55)
old_state = [3, 1, 2, 4]
new_state = [2, 1, 3, 4]
e_old = conflicts([x - 1 for x in old_state])
e_new = conflicts([x - 1 for x in new_state])
dE = e_new - e_old
T = 10
P = math.exp(-dE / T)
rno = random.random()
print("Old state :", old_state)
print("E old =", e_old)
print("New state :", new_state)
print("E new =", e_new)
print("dE =", dE)
print("T =", T)
print("P =", round(P, 4))
print("RNo =", round(rno, 2))
print("Accepted." if rno < P else "Rejected.")
