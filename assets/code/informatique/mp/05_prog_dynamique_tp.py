"""TP 5 (MP) : programmation dynamique -- corrigé."""
import random


# 1. Fibonacci
def fib_compte(n):
    if n < 2:
        return n, 1
    a, x = fib_compte(n - 1)
    b, y = fib_compte(n - 2)
    return a + b, x + y + 1


def fib_memo(n, memo=None):
    if memo is None:
        memo = {}
    if n < 2:
        return n
    if n not in memo:
        memo[n] = fib_memo(n - 1, memo) + fib_memo(n - 2, memo)
    return memo[n]


def fib_iter(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


for n in range(15):
    valeur, appels = fib_compte(n)
    assert valeur == fib_iter(n) and appels == 2 * fib_iter(n + 1) - 1
assert fib_memo(90) == fib_iter(90) == 2880067194370816120
print("F(20) naïf :", fib_compte(20)[1], "appels")


# 2. Rendu de monnaie et sac à dos
def rendu(pieces, S):
    D = [0] * (S + 1)
    choix = [0] * (S + 1)
    for s in range(1, S + 1):
        D[s] = float("inf")
        for v in pieces:
            if v <= s and 1 + D[s - v] < D[s]:
                D[s], choix[s] = 1 + D[s - v], v
    res = []
    while S > 0:
        res.append(choix[S])
        S -= choix[S]
    return res


assert rendu([1, 3, 4], 6) == [3, 3]
assert len(rendu([1, 4, 5], 8)) == 2


def sac(objets, P):
    n = len(objets)
    D = [[0] * (P + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        p, v = objets[i - 1]
        for w in range(P + 1):
            D[i][w] = D[i - 1][w]
            if p <= w and v + D[i - 1][w - p] > D[i][w]:
                D[i][w] = v + D[i - 1][w - p]
    pris, w = [], P
    for i in range(n, 0, -1):
        if D[i][w] != D[i - 1][w]:
            pris.append(objets[i - 1])
            w -= objets[i - 1][0]
    return D[n][P], pris


def sac_exhaustif(objets, P, i=0):
    if i == len(objets):
        return 0
    p, v = objets[i]
    meilleur = sac_exhaustif(objets, P, i + 1)
    if p <= P:
        meilleur = max(meilleur, v + sac_exhaustif(objets, P - p, i + 1))
    return meilleur


assert sac([(6, 30), (3, 14), (4, 16), (2, 9)], 10)[0] == 46
assert sac([(2, 3), (3, 4), (4, 5), (5, 6)], 5)[0] == 7
random.seed(2)
for _ in range(200):
    objets = [(random.randint(1, 10), random.randint(1, 30)) for _ in range(8)]
    valeur, pris = sac(objets, 25)
    assert valeur == sac_exhaustif(objets, 25) == sum(v for _, v in pris)
    assert sum(p for p, _ in pris) <= 25


# 3. Comparer deux mots
def plssc(X, Y):
    n, m = len(X), len(Y)
    L = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if X[i - 1] == Y[j - 1]:
                L[i][j] = 1 + L[i - 1][j - 1]
            else:
                L[i][j] = max(L[i - 1][j], L[i][j - 1])
    res, i, j = [], n, m
    while i > 0 and j > 0:
        if X[i - 1] == Y[j - 1]:
            res.append(X[i - 1])
            i, j = i - 1, j - 1
        elif L[i - 1][j] >= L[i][j - 1]:
            i -= 1
        else:
            j -= 1
    res.reverse()
    return res


assert "".join(plssc("ABCBDAB", "BDCABA")) == "BCBA"
assert plssc([20, 23, 75, 18, 54, 6, 3, 18],
             [6, 23, 20, 18, 6, 54, 3, 13, 6, 18]) == [20, 18, 54, 6, 18]


def levenshtein(a, b):
    avant = list(range(len(b) + 1))
    for i in range(1, len(a) + 1):
        ligne = [i] + [0] * len(b)
        for j in range(1, len(b) + 1):
            c = 0 if a[i - 1] == b[j - 1] else 1
            ligne[j] = min(avant[j] + 1, ligne[j - 1] + 1, avant[j - 1] + c)
        avant = ligne
    return avant[-1]


assert levenshtein("chat", "chien") == 3
assert levenshtein("niche", "chien") == 4
assert levenshtein("", "abc") == 3


def suggestions(mot, dictionnaire, k):
    return [m for m in dictionnaire if levenshtein(mot, m) <= k]


assert suggestions("maisn", ["maison", "raisin", "main", "voiture"], 1) == ["maison", "main"]


# 4. Chaîne de matrices
def chaine(T):
    n = len(T) - 1
    C = [[0] * n for _ in range(n)]
    P = [[0] * n for _ in range(n)]
    for d in range(1, n):
        for i in range(n - d):
            j = i + d
            C[i][j] = float("inf")
            for k in range(i, j):
                cout = C[i][k] + C[k + 1][j] + T[i] * T[k + 1] * T[j + 1]
                if cout < C[i][j]:
                    C[i][j], P[i][j] = cout, k

    def texte(i, j):
        if i == j:
            return "M" + str(i)
        return "(" + texte(i, P[i][j]) + texte(P[i][j] + 1, j) + ")"
    return C[0][n - 1], texte(0, n - 1)


assert chaine([20, 10, 35, 8, 12]) == (6160, "(M0((M1M2)M3))")


# 5. Chemin dans une grille
def chemin(M):
    n, m = len(M), len(M[0])
    R = [ligne[:] for ligne in M]
    for i in range(n - 2, -1, -1):
        for j in range(m):
            R[i][j] += min(R[i + 1][max(j - 1, 0):j + 2])
    j = R[0].index(min(R[0]))
    cout, C = R[0][j], [j]
    for i in range(1, n):
        voisins = [k for k in (j - 1, j, j + 1) if 0 <= k < m]
        j = min(voisins, key=lambda k: R[i][k])
        C.append(j)
    return cout, C


def chemin_exhaustif(M, i, j):
    if i == len(M) - 1:
        return M[i][j]
    return M[i][j] + min(chemin_exhaustif(M, i + 1, k)
                         for k in (j - 1, j, j + 1) if 0 <= k < len(M[0]))


for _ in range(100):
    M = [[random.randint(0, 99) for _ in range(5)] for _ in range(5)]
    cout, C = chemin(M)
    assert cout == min(chemin_exhaustif(M, 0, j) for j in range(5))
    assert cout == sum(M[i][C[i]] for i in range(5))

print("TP 5 : tous les tests passent")
