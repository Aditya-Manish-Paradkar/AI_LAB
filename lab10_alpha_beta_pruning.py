# Lab-10 : Alpha-Beta pruning
# A tree is a nested list : [child, child, ...] ; a leaf is a number (its utility).
import math

pruned = 0          # counts the branches that are cut off


def is_terminal(node):
    return not isinstance(node, list)


def max_value(node, alpha, beta):
    global pruned
    if is_terminal(node):
        return node                                   # return utility
    v = -math.inf
    for k, nxt in enumerate(node):
        v = max(v, min_value(nxt, alpha, beta))
        if v >= beta:                                 # cut-off
            pruned += len(node) - k - 1
            return v
        alpha = max(alpha, v)
    return v


def min_value(node, alpha, beta):
    global pruned
    if is_terminal(node):
        return node
    v = math.inf
    for k, nxt in enumerate(node):
        v = min(v, max_value(nxt, alpha, beta))
        if v <= alpha:                                # cut-off
            pruned += len(node) - k - 1
            return v
        beta = min(beta, v)
    return v


def alpha_beta(state):
    """alpha = -inf , beta = +inf ; returns (best value, index of best move) using Max."""
    alpha, beta = -math.inf, math.inf
    best_value, best_move = -math.inf, None
    for k, nxt in enumerate(state):
        v = min_value(nxt, alpha, beta)
        if v > best_value:
            best_value, best_move = v, k
        alpha = max(alpha, best_value)
    return best_value, best_move


# ------------------------------------------------------------------
# example :  [] -> Max , O -> Min     (root = Max)
# ------------------------------------------------------------------
example = [[[10, 9], [14, 18]],
           [[5, 4], [50, 3]]]
print("example:")
print("[] -> Max")
print("O  -> Min")
value, move = alpha_beta(example)
print("Root (Max) value =", value)
print("Branches pruned  =", pruned)

# ------------------------------------------------------------------
# Code output
# ------------------------------------------------------------------
tree = [[3, 5], [9, 1]]
pruned = 0
best_value, best_move = alpha_beta(tree)
print()
print("Code Output:")
print(f"Max -> best({best_value})")
print("   ".join(f"Min {tuple(child)}" for child in tree))
print("best_value =", best_value)
