# Lab-7 : First Order Logic - Unification
# Variables are the lower-case letters u..z ; everything else (a, b, ...) is a constant.
# A compound term / predicate is a tuple: ("P", "x", ("h", "y"))  ==  P(x, h(y))

FAILURE = None
VARIABLES = set("uvwxyz")


def is_var(t):
    return isinstance(t, str) and t in VARIABLES


def is_compound(t):
    return isinstance(t, tuple)


def to_str(t):
    if is_compound(t):
        return f"{t[0]}({', '.join(to_str(x) for x in t[1:])})"
    return t


def apply(theta, t):
    if is_var(t):
        return apply(theta, theta[t]) if t in theta else t
    if is_compound(t):
        return (t[0],) + tuple(apply(theta, x) for x in t[1:])
    return t


def occurs(var, t):
    if var == t:
        return True
    return is_compound(t) and any(occurs(var, x) for x in t[1:])


def unify(p1, p2):
    """Unify(psi1, psi2) -> dict of substitutions ({} = NIL) or FAILURE."""
    # 1) one of them is a variable or a constant
    if not is_compound(p1) or not is_compound(p2):
        if p1 == p2:                                   # (a) identical -> NIL
            return {}
        if is_var(p1):                                 # (b)
            return FAILURE if occurs(p1, p2) else {p1: p2}
        if is_var(p2):                                 # (c)
            return FAILURE if occurs(p2, p1) else {p2: p1}
        return FAILURE                                 # (d)
    # 2) predicate / function symbols must be the same
    if p1[0] != p2[0]:
        return FAILURE
    # 3) same number of arguments
    if len(p1) != len(p2):
        return FAILURE
    # 4) SUBST = NIL
    subst = {}
    # 5) for i = 1 to number of elements
    for a, b in zip(p1[1:], p2[1:]):
        s = unify(apply(subst, a), apply(subst, b))
        if s is FAILURE:
            return FAILURE
        subst = {k: apply(s, v) for k, v in subst.items()}
        subst.update(s)
    return subst


def show_subst(s):
    return "{" + ", ".join(f"{k}/{to_str(v)}" for k, v in s.items()) + "}"


# ---------------- condition (1) ----------------
t1 = ("P", "x", ("h", "y"))
t2 = ("P", "a", ("f", "z"))
print(f"Unify {to_str(t1)} and {to_str(t2)}")
r = unify(t1, t2)
print("Failure" if r is FAILURE else show_subst(r))
print("It fails because f != h as predicate")

# ---------------- example : P(x, a)  and  P(b, y) ----------------
t1 = ("P", "x", "a")
t2 = ("P", "b", "y")
print()
print(f"Unify {to_str(t1)} and {to_str(t2)}")
print("(1) P = P  -> predicate is same")
print(f"(2) {len(t1) - 1} arg = {len(t2) - 1} arg")
r = unify(t1, t2)
print("(3) " + ", ".join(f"{k} -> {to_str(v)}" for k, v in r.items()))
print("No conflict")
print("Substitution :", show_subst(r))

# ---------------- condition (2) : clashing constants ----------------
t1 = ("P", "x", "x")
t2 = ("P", "a", "b")
print()
print(f"Unify {to_str(t1)} and {to_str(t2)}")
r = unify(t1, t2)
print("Failure" if r is FAILURE else show_subst(r))
print("Same variable x gets two different constants (a and b) which are clashing")
