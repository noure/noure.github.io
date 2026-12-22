"""TP 1 (MP) : mesurer la complexité. Corrigé."""
import math
import random
import time


# --- Q1, Q2 : recherches
def recherche_seq(L, x):
    c = 0
    for y in L:
        c = c + 1
        if y == x:
            return True, c
    return False, c


def recherche_dicho(L, x):
    g, d, c = 0, len(L) - 1, 0
    while g <= d:
        c = c + 1
        m = (g + d) // 2
        if L[m] == x:
            return True, c
        if L[m] < x:
            g = m + 1
        else:
            d = m - 1
    return False, c


# --- Q3, Q4
def doublons_compte(L):
    n, c = len(L), 0
    for i in range(n):
        for j in range(i + 1, n):
            c = c + 1
            if L[i] == L[j]:
                return True, c
    return False, c


def hanoi_compte(n):
    if n == 0:
        return 0
    return hanoi_compte(n - 1) + 1 + hanoi_compte(n - 1)


# --- Q5, Q6 : récursivité
def puissance_compte(x, n):
    if n == 0:
        return 1, 0
    y, c = puissance_compte(x, n // 2)
    if n % 2 == 0:
        return y * y, c + 1
    return y * y * x, c + 2


def fibo_compte(n):
    if n < 2:
        return n, 1
    a, p = fibo_compte(n - 1)
    b, q = fibo_compte(n - 2)
    return a + b, p + q + 1


def fibo_memo(n, memo):
    if n < 2:
        return n
    if n not in memo:
        memo[n] = fibo_memo(n - 1, memo) + fibo_memo(n - 2, memo)
    return memo[n]


# --- Q7, Q8 : somme maximale d'une tranche
def tranche_cubique(L):
    best = 0
    n = len(L)
    for i in range(n):
        for j in range(i + 1, n + 1):
            s = 0
            for k in range(i, j):
                s = s + L[k]
            if s > best:
                best = s
    return best


def tranche_quadratique(L):
    best = 0
    for i in range(len(L)):
        s = 0
        for j in range(i, len(L)):
            s = s + L[j]
            if s > best:
                best = s
    return best


def tranche_lineaire(L):
    best = 0
    fin = 0  # meilleure somme d'une tranche finissant ici
    for x in L:
        fin = max(0, fin + x)
        best = max(best, fin)
    return best


def chrono(f, L):
    t = time.perf_counter()
    f(L)
    return time.perf_counter() - t


if __name__ == "__main__":
    L = list(range(1000))
    assert recherche_seq(L, 0) == (True, 1)
    assert recherche_seq(L, -5) == (False, 1000)
    for n in [10, 100, 1000, 10**4, 10**5, 10**6]:
        T = range(n)
        borne = int(math.log2(n)) + 1
        for x in [-1, 0, n // 3, n - 1, n]:
            trouve, c = recherche_dicho(T, x)
            assert trouve == (0 <= x < n) and c <= borne
        print(n, "éléments : au plus", borne, "tours de dichotomie")
    for n in [2, 10, 50]:
        assert doublons_compte(list(range(n))) == (False, n * (n - 1) // 2)
    for n in range(16):
        assert hanoi_compte(n) == 2**n - 1

    v, c = puissance_compte(3, 1000)
    assert v == 3**1000
    print("multiplications pour x^1000 :", c, "(naïf : 1000)")
    assert c <= 2 * (int(math.log2(1000)) + 1)

    for n in [10, 20, 25]:
        v, appels = fibo_compte(n)
        assert v == fibo_memo(n, {})
        print("fibo", n, ":", v, "en", appels, "appels")
    assert fibo_memo(90, {}) == 2880067194370816120

    random.seed(1)
    for essai in range(200):
        L = [random.randint(-20, 20) for i in range(random.randint(0, 25))]
        assert tranche_cubique(L) == tranche_quadratique(L) == tranche_lineaire(L)
    assert tranche_lineaire([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6

    for n in [1000, 2000, 4000]:
        L = [random.randint(-20, 20) for i in range(n)]
        print(n, "quadratique %.4f s" % chrono(tranche_quadratique, L),
              "linéaire %.6f s" % chrono(tranche_lineaire, L))
    print("tous les tests passent")
