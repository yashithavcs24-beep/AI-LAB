variables = ['x', 'y', 'z', 'u', 'v', 'w']

def apply_substitution(term, subst):
    if isinstance(term, str):
        if term in subst:
            return apply_substitution(subst[term], subst)
        return term

    name, args = term
    return (name, [apply_substitution(a, subst) for a in args])


def occurs(var, term, subst):
    term = apply_substitution(term, subst)

    if isinstance(term, str):
        return var == term

    return any(occurs(var, a, subst) for a in term[1])


def unify(a, b, subst):

    a = apply_substitution(a, subst)
    b = apply_substitution(b, subst)

    if a == b:
        return True

    if isinstance(a, str) and a in variables:
        if occurs(a, b, subst):
            return False
        subst[a] = b
        return True

    if isinstance(b, str) and b in variables:
        if occurs(b, a, subst):
            return False
        subst[b] = a
        return True

    if not isinstance(a, tuple) or not isinstance(b, tuple):
        return False

    if a[0] != b[0]:
        return False

    if len(a[1]) != len(b[1]):
        return False

    for x, y in zip(a[1], b[1]):
        if not unify(x, y, subst):
            return False

    return True


def display(term):
    if isinstance(term, str):
        return term

    return term[0] + "(" + ", ".join(display(a) for a in term[1]) + ")"


P1 = ('Eats', ['x', 'Apple'])
P2 = ('Eats', ['Riya', 'y'])

subst = {}

print("First Order Logic Unification")

print("Expression 1:", display(P1))
print("Expression 2:", display(P2))

if unify(P1, P2, subst):
    print("Unification Successful")
    print("MGU:")

    for key, value in subst.items():
        print(key, "->", display(value))
else:
    print("Unification Failed")
    print("FAILURE")

