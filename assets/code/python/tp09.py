"""TP 09 -- Programmation dynamique."""
from functools import cache


# --- Q1. Coefficients binomiaux en mémoire O(k)
def binomial(n, k):
    ligne = [1] + [0] * k
    for i in range(1, n + 1):
        for j in range(min(i, k), 0, -1):   # de droite à gauche
            ligne[j] += ligne[j - 1]
    return ligne[k]


# --- Q2. Partitions d'un entier
@cache
def partitions(n, m):
    """Nombre de partitions de n en parts <= m."""
    if n == 0:
        return 1
    if n < 0 or m == 0:
        return 0
    return partitions(n - m, m) + partitions(n, m - 1)


# --- Q3. Chemin de somme maximale dans un triangle
def triangle(T):
    best = list(T[-1])
    for ligne in reversed(T[:-1]):
        best = [x + max(best[j], best[j + 1]) for j, x in enumerate(ligne)]
    return best[0]


# --- Q4. Rendu de monnaie
def rendu_glouton(pieces, s):
    res = []
    for p in sorted(pieces, reverse=True):
        while s >= p:
            res.append(p)
            s -= p
    return res if s == 0 else None


def rendu_optimal(pieces, s):
    INF = float("inf")
    nb, choix = [0] + [INF] * s, [None] * (s + 1)
    for x in range(1, s + 1):
        for p in pieces:
            if p <= x and nb[x - p] + 1 < nb[x]:
                nb[x], choix[x] = nb[x - p] + 1, p
    if nb[s] == INF:
        return None
    res = []
    while s:
        res.append(choix[s])
        s -= choix[s]
    return res


# --- Q5. Sac à dos
def sac_a_dos(objets, C):
    """objets : liste de (nom, poids, valeur). Renvoie (valeur max, noms)."""
    n = len(objets)
    V = [[0] * (C + 1) for _ in range(n + 1)]
    for i, (_, w, v) in enumerate(objets, 1):
        for c in range(C + 1):
            V[i][c] = V[i-1][c]
            if w <= c:
                V[i][c] = max(V[i][c], V[i-1][c-w] + v)
    pris, c = [], C
    for i in range(n, 0, -1):
        if V[i][c] != V[i-1][c]:
            pris.append(objets[i-1][0])
            c -= objets[i-1][1]
    return V[n][C], pris[::-1]


# --- Q6. Plus longue sous-suite commune
def plssc(u, v):
    n, m = len(u), len(v)
    L = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if u[i-1] == v[j-1]:
                L[i][j] = L[i-1][j-1] + 1
            else:
                L[i][j] = max(L[i-1][j], L[i][j-1])
    s, i, j = [], n, m
    while i and j:
        if u[i-1] == v[j-1]:
            s.append(u[i-1])
            i, j = i - 1, j - 1
        elif L[i-1][j] >= L[i][j-1]:
            i -= 1
        else:
            j -= 1
    return "".join(reversed(s))


# --- Q7. Distance d'édition, deux lignes en mémoire
def levenshtein(u, v):
    prec = list(range(len(v) + 1))
    for i, a in enumerate(u, 1):
        cour = [i]
        for j, b in enumerate(v, 1):
            cour.append(min(prec[j] + 1, cour[j-1] + 1, prec[j-1] + (a != b)))
        prec = cour
    return prec[-1]


# --- Q8. Sous-tableau de somme maximale (Kadane)
def kadane(L):
    best = fin = L[0]
    deb, sol = 0, (0, 1)
    for j in range(1, len(L)):
        if fin < 0:
            fin, deb = L[j], j
        else:
            fin += L[j]
        if fin > best:
            best, sol = fin, (deb, j + 1)
    return best, sol


if __name__ == "__main__":
    print("Q1", binomial(10, 4), binomial(60, 30))
    print("Q2", [partitions(n, n) for n in range(1, 11)], partitions(100, 100))
    T = [[3], [7, 4], [2, 4, 6], [8, 5, 9, 3]]
    print("Q3", triangle(T))
    for pieces, s in (([1, 2, 5, 10, 20, 50], 88), ([1, 3, 4], 6), ([3, 7], 5)):
        print(f"Q4 {pieces}, s = {s}")
        print(f"   glouton {rendu_glouton(pieces, s)} | optimal {rendu_optimal(pieces, s)}")
    objets = [("carte", 1, 1), ("lampe", 3, 4), ("corde", 4, 5), ("tente", 5, 7)]
    print("Q5", sac_a_dos(objets, 7))
    print("Q6", plssc("POLYNOME", "MONOTONE"), plssc("ABCBDAB", "BDCABA"))
    for u, v in (("chien", "niche"), ("maths", "math"), ("kitten", "sitting")):
        print(f"Q7 d({u}, {v}) = {levenshtein(u, v)}")
    L = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    s, (i, j) = kadane(L)
    print("Q8", s, L[i:j])
    naif = max(sum(L[a:b]) for a in range(len(L)) for b in range(a+1, len(L)+1))
    print("   force brute :", naif)
