# Lab-8 : Forward chaining  (FOL-FC-Ask)
# Variables = lower-case names (x, p, q, r) ; constants/predicates start with a capital letter.
# Atom  = tuple  ("Human", "Socrates")   ==  Human(Socrates)
# Rule  = (list_of_premises, conclusion)

FAILURE = None


def is_var(t):
    return isinstance(t, str) and t[0].islower()


def to_str(a):
    if isinstance(a, tuple):
        if len(a) == 1:                  # propositional symbol such as A or B
            return a[0]
        return f"{a[0]}({','.join(to_str(x) for x in a[1:])})"
    return a


def subst(theta, t):                      # SUBST(theta, t)
    if isinstance(t, tuple):
        return (t[0],) + tuple(subst(theta, x) for x in t[1:])
    return theta.get(t, t) if is_var(t) else t


def unify(x, y, theta=None):
    theta = {} if theta is None else theta
    if theta is FAILURE:
        return FAILURE
    if x == y:
        return theta
    if is_var(x):
        return unify_var(x, y, theta)
    if is_var(y):
        return unify_var(y, x, theta)
    if isinstance(x, tuple) and isinstance(y, tuple) and len(x) == len(y) and x[0] == y[0]:
        for a, b in zip(x[1:], y[1:]):
            theta = unify(a, b, theta)
            if theta is FAILURE:
                return FAILURE
        return theta
    return FAILURE


def unify_var(var, val, theta):
    if var in theta:
        return unify(theta[var], val, theta)
    if is_var(val) and val in theta:
        return unify(var, theta[val], theta)
    return {**theta, var: val}


def match_all(premises, facts, theta):
    """All substitutions that make every premise p1 ^ ... ^ pn match a known fact."""
    if not premises:
        yield theta
        return
    first, rest = premises[0], premises[1:]
    for f in facts:
        t = unify(subst(theta, first), f, dict(theta))
        if t is not FAILURE:
            yield from match_all(rest, facts, t)


def fol_fc_ask(kb_rules, kb_facts, alpha):
    facts = list(kb_facts)
    while True:
        new = []                                          # inferred on each iteration
        for premises, q in kb_rules:                      # each rule (p1 ^ ... ^ pn => q)
            for theta in match_all(premises, facts, {}):  # each theta with SUBST(theta,p1..pn) = SUBST(theta,p1'..pn')
                q2 = subst(theta, q)                      # q' <- SUBST(theta, q)
                if q2 not in facts and q2 not in new:     # q' does not unify with something in KB
                    new.append(q2)
                    phi = unify(q2, alpha)
                    if phi is not FAILURE:                # phi is not fail -> return phi
                        facts.extend(new)
                        return phi, facts
        if not new:                                       # until new = {}
            return FAILURE, facts
        facts.extend(new)                                 # add new to KB


# =========================== A and B ===========================
print("A = It is raining")
print("B = The road is wet")
phi, facts = fol_fc_ask([([("A",)], ("B",))], [("A",)], ("B",))
print("A -> B  and  A is true, so B is inferred")
print("Final facts:", [to_str(f) for f in facts])

# =========================== Socrates ===========================
print()
print("C = All humans are mortal")
print("D = Socrates is a human")
rules = [([("Human", "x")], ("Mortal", "x"))]                # forall x Human(x) -> Mortal(x)
facts = [("Human", "Socrates")]
phi, facts = fol_fc_ask(rules, facts, ("Mortal", "Socrates"))
print(to_str(("Mortal", "Socrates")))
print("Final facts:", [to_str(f) for f in facts])

# ====================== Crime example (Robert) ======================
print()
print("It is a crime for an American to sell weapons to hostile nations")
rules = [
    # (1) American(p) ^ Weapon(q) ^ Sells(p,q,r) ^ Hostile(r) => Criminal(p)
    ([("American", "p"), ("Weapon", "q"), ("Sells", "p", "q", "r"), ("Hostile", "r")], ("Criminal", "p")),
    # (5) Missile(x) ^ Owns(A,x) => Sells(Robert,x,A)
    ([("Missile", "x"), ("Owns", "A", "x")], ("Sells", "Robert", "x", "A")),
    # (6) Missile(x) => Weapon(x)
    ([("Missile", "x")], ("Weapon", "x")),
    # (7) Enemy(x,America) => Hostile(x)
    ([("Enemy", "x", "America")], ("Hostile", "x")),
]
facts = [
    ("Owns", "A", "T1"),         # (3) Owns(A,T1)      (Skolem constant T1 replaces "exists x")
    ("Missile", "T1"),           # (4) Missile(T1)
    ("American", "Robert"),      # (8) American(Robert)
    ("Enemy", "A", "America"),   # (9) Enemy(A,America)
]
phi, facts = fol_fc_ask(rules, facts, ("Criminal", "Robert"))
print("Query Criminal(Robert) :", "proved" if phi is not FAILURE else "not proved")
print("Final facts:", [to_str(f) for f in facts])
