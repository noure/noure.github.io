"""TP 07 -- Pivot de Gauss : systèmes, déterminant, rang, inverse."""
from fractions import Fraction
import numpy as np


# --- Q1. Opérations élémentaires
def echange(M, i, j):
    M[i], M[j] = M[j], M[i]


def transvection(M, i, j, c):
    """L_i <- L_i + c L_j"""
    M[i] = [x + c * y for x, y in zip(M[i], M[j])]


# --- Q2. Échelonnement avec pivot partiel
def echelonne(A, eps=0):
    """Renvoie (M échelonnée, rang, signe des échanges). A n'est pas modifiée."""
    M = [list(L) for L in A]
    n, p = len(M), len(M[0])
    r, signe = 0, 1
    for j in range(p):
        if r == n:
            break
        k = max(range(r, n), key=lambda i: abs(M[i][j]))
        if abs(M[k][j]) <= eps:
            continue
        if k != r:
            echange(M, r, k)
            signe = -signe
        for i in range(r + 1, n):
            transvection(M, i, r, -M[i][j] / M[r][j])
        r += 1
    return M, r, signe


# --- Q3. Déterminant
def det(A):
    M, _, d = echelonne(A)
    for i in range(len(A)):
        d *= M[i][i]
    return d


# --- Q4. Système de Cramer
def resout(A, b, eps=0):
    n = len(A)
    M, _, _ = echelonne([list(L) + [y] for L, y in zip(A, b)], eps)
    x = [0] * n
    for i in range(n - 1, -1, -1):
        if M[i][i] == 0:
            raise ValueError("matrice non inversible")
        s = sum(M[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (M[i][n] - s) / M[i][i]
    return x


# --- Q5. Rang (calcul exact)
def rang(A):
    return echelonne([[Fraction(x) for x in L] for L in A])[1]


# --- Q6. Inverse par Gauss-Jordan
def inverse(A):
    n = len(A)
    M = [[Fraction(x) for x in L] + [Fraction(int(i == j)) for j in range(n)]
         for i, L in enumerate(A)]
    for j in range(n):
        k = next((i for i in range(j, n) if M[i][j] != 0), None)
        if k is None:
            raise ValueError("matrice non inversible")
        echange(M, j, k)
        piv = M[j][j]
        M[j] = [x / piv for x in M[j]]
        for i in range(n):
            if i != j:
                transvection(M, i, j, -M[i][j])
    return [L[n:] for L in M]


# --- Q7. Sans recherche de pivot (système 2 x 2)
def sans_pivot(a11, a12, b1, a21, a22, b2):
    c = a21 / a11
    y = (b2 - c * b1) / (a22 - c * a12)
    return [(b1 - a12 * y) / a11, y]


# --- Q8. Matrices de Hilbert
def hilbert(n):
    return [[Fraction(1, i + j + 1) for j in range(n)] for i in range(n)]


if __name__ == "__main__":
    A = [[2, 1, -1], [-3, -1, 2], [-2, 1, 2]]
    AF = [[Fraction(x) for x in L] for L in A]
    M, r, s = echelonne(AF)
    print("Q2 rang", r, "signe", s)
    for L in M:
        print("   ", [str(x) for x in L])
    print("Q3 det =", det(AF), "| numpy :", round(float(np.linalg.det(A)), 10))
    x = resout(AF, [Fraction(v) for v in (8, -11, -3)])
    print("Q4 solution :", [str(t) for t in x])
    print("Q5 rangs :", rang([[1, 2, 3], [4, 5, 6], [7, 8, 9]]), rang(A),
          rang([[0, 0], [0, 0]]))
    for L in inverse(A):
        print("Q6  ", [str(t) for t in L])
    d = 1e-20
    print("Q7 sans pivot :", sans_pivot(d, 1.0, 1.0, 1.0, 1.0, 2.0))
    print("   avec pivot :", resout([[d, 1.0], [1.0, 1.0]], [1.0, 2.0]))
    for n in (4, 8, 12, 14):
        H = hilbert(n)
        b = [sum(L) for L in H]                  # solution exacte : (1, ..., 1)
        exact = resout(H, b) == [1] * n
        Hf = [[float(t) for t in L] for L in H]
        xf = resout(Hf, [float(t) for t in b])
        err = max(abs(t - 1) for t in xf)
        print(f"Q8 n={n:<3} exact : {exact}   erreur en flottants : {err:.0e}")
