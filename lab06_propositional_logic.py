# Lab-6 : Propositional logic - entailment using a truth table
# KB |= alpha  if alpha is True in every row where KB is True.
from itertools import product


def tf(x):
    return "T" if x else "F"


def entails(symbols, kb, alpha):
    """Return (entails?, rows where KB is true)."""
    rows = []
    for values in product([False, True], repeat=len(symbols)):
        model = dict(zip(symbols, values))
        if kb(model):                       # fetch only the rows where KB is true
            rows.append((model, alpha(model)))
    return all(a for _, a in rows), rows


# ------------------------------------------------------------------
# Example 1 :  P = I am here , Q = My friend is here , KB = P v Q
# ------------------------------------------------------------------
print("P = I am here")
print("Q = My friend is here")
print("KB = P v Q")
print()
print("P(Me)  Q(F)  P v Q")
ok, rows = entails(["P", "Q"], lambda m: m["P"] or m["Q"], lambda m: m["P"])
for m, a in rows:
    print(f"  {tf(m['P'])}      {tf(m['Q'])}      T")
print()
print("alpha = P")
bad = [m for m, a in rows if not a]
for m in bad:
    print(f"P(Me)={tf(m['P'])}  Q(F)={tf(m['Q'])}  P v Q(KB)=T")
print("(alpha = P) not present")
print("alpha = True, but P != True")
print("KB |= P" if ok else "KB does not entail P   (KB |/= P)")

# ------------------------------------------------------------------
# Example 2 :  KB = (Q -> P) ^ (P -> ~Q) ^ (Q v R)   , query R
# ------------------------------------------------------------------
print()
print("KB = (Q -> P) ^ (P -> ~Q) ^ (Q v R)")
print()
print("P  Q  R  | Q->P  P->~Q  QvR | KB")
symbols = ["P", "Q", "R"]
for values in product([False, True], repeat=3):
    m = dict(zip(symbols, values))
    c1 = (not m["Q"]) or m["P"]
    c2 = (not m["P"]) or (not m["Q"])
    c3 = m["Q"] or m["R"]
    print(f"{tf(m['P'])}  {tf(m['Q'])}  {tf(m['R'])}  |  {tf(c1)}     {tf(c2)}      {tf(c3)}  | {tf(c1 and c2 and c3)}")

kb = lambda m: ((not m["Q"]) or m["P"]) and ((not m["P"]) or (not m["Q"])) and (m["Q"] or m["R"])
ok, rows = entails(symbols, kb, lambda m: m["R"])
print()
print("Rows where KB is true :", [tuple(tf(m[s]) for s in symbols) for m, _ in rows])
print("In all those cases R is", "True" if ok else "not always True")
print("KB |= R" if ok else "KB does not entail R   (KB |/= R)")
