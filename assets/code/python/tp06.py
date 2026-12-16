"""TP 06 -- Polynômes : listes de coefficients, p[k] = coefficient de X^k."""
from fractions import Fraction


# --- Q1. Forme normale et affichage
def normalise(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def affiche(p):
    p = normalise(p)
    if not p:
        return "0"
    s = ""
    for k in range(len(p) - 1, -1, -1):
        c = p[k]
        if c == 0:
            continue
        signe = "-" if c < 0 else "+"
        s += (f" {signe} " if s else ("-" if c < 0 else ""))
        m = "" if k == 0 else "X" if k == 1 else f"X^{k}"
        s += str(abs(c)) if abs(c) != 1 or k == 0 else ""
        s += m
    return s


# --- Q2. Somme et produit
def somme(p, q):
    r = [0] * max(len(p), len(q))
    for k, c in enumerate(p):
        r[k] += c
    for k, c in enumerate(q):
        r[k] += c
    return normalise(r)


def produit(p, q):
    if not p or not q:
        return []
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return normalise(r)


# --- Q3. Horner
def horner(p, x):
    y = 0
    for c in reversed(p):
        y = y * x + c
    return y


# --- Q4. Dérivée
def derive(p):
    return normalise([k * p[k] for k in range(1, len(p))])


# --- Q5. Division euclidienne
def division(a, b):
    b = normalise(b)
    if not b:
        raise ZeroDivisionError("division par le polynôme nul")
    r = [Fraction(c) for c in normalise(a)]
    q = [Fraction(0)] * max(len(r) - len(b) + 1, 0)
    while len(r) >= len(b):            # variant : len(r)
        d = len(r) - len(b)
        c = r[-1] / b[-1]
        q[d] = c
        for k, bk in enumerate(b):
            r[k + d] -= c * bk
        r = normalise(r)
    return normalise(q), r


# --- Q6. PGCD unitaire
def pgcd(a, b):
    a, b = normalise(a), normalise(b)
    while b:
        a, b = b, division(a, b)[1]
    return [Fraction(c) / a[-1] for c in a] if a else []


# --- Q7. Multiplicité d'une racine
def multiplicite(p, r):
    p = normalise(p)
    if not p:
        raise ValueError("polynôme nul")
    m = 0
    while horner(p, r) == 0:
        p, m = derive(p), m + 1
    return m


# --- Q8. Interpolation de Lagrange
def lagrange(points):
    P = []
    for i, (xi, yi) in enumerate(points):
        L = [Fraction(yi)]
        for j, (xj, _) in enumerate(points):
            if j != i:
                L = produit(L, [Fraction(-xj, xi - xj), Fraction(1, xi - xj)])
        P = somme(P, L)
    return P


# --- Q9. Polynômes de Tchebychev
def tchebychev(n):
    T = [[1], [0, 1]]
    while len(T) <= n:
        T.append(somme(produit([0, 2], T[-1]), [-c for c in T[-2]]))
    return T[n]


if __name__ == "__main__":
    p, q = [-1, 0, 1], [1, 1]
    print("Q1", affiche([3, -1, 0, 2, 0]), "|", affiche([0, 0]), "|", affiche(p))
    print("Q2", affiche(somme(p, q)), "|", affiche(produit(p, q)))
    print("Q3", horner([1, -3, 0, 2], 5), 2 * 5**3 - 3 * 5 + 1)
    print("Q4", affiche(derive([5, 4, 3, 2])))
    a, b = [1, 0, -2, 0, 3], [1, 1, 1]
    Q, R = division(a, b)
    print("Q5 quotient :", affiche(Q), "  reste :", affiche(R))
    print("   vérification :", somme(produit(Q, b), R) == a)
    A = produit(produit([-1, 1], [-1, 1]), [2, 1])      # (X-1)^2 (X+2)
    B = produit([-1, 1], [-3, 1])                       # (X-1)(X-3)
    print("Q6 pgcd(A, B) =", affiche(pgcd(A, B)), "| pgcd(A, A') =", affiche(pgcd(A, derive(A))))
    print("Q7", multiplicite(A, 1), multiplicite(A, -2), multiplicite(A, 0))
    P = lagrange([(0, 0), (1, 1), (2, 5), (3, 14)])
    print("Q8", affiche(P), "| valeur en 10 :", horner(P, 10))
    for n in range(2, 7):
        print(f"Q9 T_{n} =", affiche(tchebychev(n)))
