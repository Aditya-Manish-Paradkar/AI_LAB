# Lab-9 : Resolution in FOL
#
# Steps to convert a sentence to CNF
#   (1) replace  a <=> b  by (a => b) ^ (b => a)   and   a => b  by  ~a v b
#   (2) move ~ inwards
#   (3) standardize variables
#   (4) skolemize           e.g.  forall x Person(x) => exists y Heart(y) ^ Has(x,y)
#                                 forall x Person(x) => Heart(H(x)) ^ Has(x,H(x))
#   (5) drop universal quantifiers
#   (6) distribute ^ over v      (a ^ b) v c  =  (a v c) ^ (b v c)
#
# The clauses below are already in CNF.  Literal = (negated?, atom)
# Atom = tuple ("Dog", "x") ; variables = lower-case, constants = Capitalised.
from itertools import count

FAILURE = None


def is_var(t):
    return isinstance(t, str) and t[0].islower()


def atom_str(a):
    return f"{a[0]}({','.join(atom_str(x) if isinstance(x, tuple) else x for x in a[1:])})"


def lit_str(l):
    return ("~" if l[0] else "") + atom_str(l[1])


def clause_str(c):
    return " v ".join(lit_str(l) for l in c) if c else "[]"


def subst(theta, t):
    if isinstance(t, tuple):
        return (t[0],) + tuple(subst(theta, x) for x in t[1:])
    return subst(theta, theta[t]) if is_var(t) and t in theta else t


def unify(x, y, theta):
    if theta is FAILURE:
        return FAILURE
    x, y = subst(theta, x), subst(theta, y)
    if x == y:
        return theta
    if is_var(x):
        return {**theta, x: y}
    if is_var(y):
        return {**theta, y: x}
    if isinstance(x, tuple) and isinstance(y, tuple) and len(x) == len(y) and x[0] == y[0]:
        for a, b in zip(x[1:], y[1:]):
            theta = unify(a, b, theta)
            if theta is FAILURE:
                return FAILURE
        return theta
    return FAILURE


_ids = count(1)


def standardize(clause):
    """Give the variables of a clause fresh names (standardize apart)."""
    n = next(_ids)
    def ren(t):
        if isinstance(t, tuple):
            return (t[0],) + tuple(ren(x) for x in t[1:])
        return f"{t}{n}" if is_var(t) else t
    return [(neg, ren(a)) for neg, a in clause]


def resolvents(c1, c2):
    """Yield (theta, resolvent) for every complementary pair of literals."""
    c2 = standardize(c2)
    for i, (n1, a1) in enumerate(c1):
        for j, (n2, a2) in enumerate(c2):
            if n1 != n2:
                theta = unify(a1, a2, {})
                if theta is not FAILURE:
                    rest = [l for k, l in enumerate(c1) if k != i] + [l for k, l in enumerate(c2) if k != j]
                    res = []
                    for neg, a in rest:
                        lit = (neg, subst(theta, a))
                        if lit not in res:
                            res.append(lit)
                    yield theta, res


def prove(kb, negated_goal):
    """Saturate the KB first, then add the negated goal and look for the empty clause.
       Returns (clauses, steps, proved).  Each step = (i, j, theta, resolvent)."""
    clauses = [list(c) for c in kb]
    steps = []

    def saturate():
        changed = True
        while changed:
            changed = False
            for i in range(len(clauses)):
                for j in range(i + 1, len(clauses)):
                    for theta, r in resolvents(clauses[i], clauses[j]):
                        if r not in clauses:
                            clauses.append(r)
                            steps.append((i, j, theta, r))
                            changed = True
                            if not r:                 # empty clause found
                                return True
        return False

    saturate()                                        # derive new facts from the KB
    clauses.append(list(negated_goal))                # add ~goal
    proved = saturate()
    return clauses, steps, proved


# =============================== Example 1 ===============================
print("Example 1")
print("(1) All dogs bark       : forall x (Dog(x) -> Bark(x))")
print("(2) Fido is a dog       : Dog(Fido)")
print("To prove Bark(Fido)")
print()
kb = [
    [(True, ("Dog", "x")), (False, ("Bark", "x"))],     # ~Dog(x) v Bark(x)
    [(False, ("Dog", "Fido"))],                          # Dog(Fido)
]
neg_goal = [(True, ("Bark", "Fido"))]                    # ~Bark(Fido)
print("(1)", clause_str(kb[0]))
print("(2)", clause_str(kb[1]))
print("(3)", clause_str(neg_goal))
clauses, steps, done = prove(kb, neg_goal)
i, j, theta, r = steps[0]
print(f"x/{theta['x']}")
print("Dog(x) = Dog(Fido)")
print("so,", clause_str([(True, ("Dog", "Fido")), (False, ("Bark", "Fido"))]))
print(clause_str(r), "  ", clause_str(neg_goal))
print("(empty)")
print("True proved" if done else "Not proved")

# =============================== Example 2 ===============================
print()
print("For example")
print("P1 : All students are Intelligent")
print("P2 : Rahul is a Student")
print("TP : Rahul is Intelligent")
kb = [
    [(True, ("Student", "x")), (False, ("Intelligent", "x"))],   # ~Student(x) v Intelligent(x)
    [(False, ("Student", "Rahul"))],                              # Student(Rahul)
]
neg_goal = [(True, ("Intelligent", "Rahul"))]
clauses, steps, done = prove(kb, neg_goal)
i, j, theta, r = steps[0]
print("Output:")
print("x =", theta["x"])
print("using P1 and P2")
print(clause_str(r))
print(clause_str(neg_goal))
print("empty clause:", clause_str(clauses[-1]) if done else "not found")
print("-> Goal proved" if done else "-> Goal not proved")
