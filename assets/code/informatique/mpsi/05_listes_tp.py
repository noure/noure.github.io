"""TP 5 (MPSI) : listes, recherche et tris simples. Corrigé autonome, vérifié par des assert."""
from copy import deepcopy
from random import randint, seed

# ---------- 1. Construire et parcourir ----------

def carres_pairs(n):
    return [k * k for k in range(n) if k % 2 == 0]


def cumul(L):
    C = [0]
    for x in L:
        C.append(C[-1] + x)
    return C


def min_max(L):
    assert len(L) > 0
    mini = maxi = L[0]
    for x in L:
        if x < mini:
            mini = x
        elif x > maxi:
            maxi = x
    return mini, maxi


assert carres_pairs(7) == [0, 4, 16, 36]
assert cumul([5, 2, 7]) == [0, 5, 7, 14]
assert min_max([8, 3, 11, 5]) == (3, 11)
assert min_max([4]) == (4, 4)

# ---------- 2. Matrices et copies ----------

def nulle(n, p):
    return [[0] * p for _ in range(n)]


def produit(A, B):
    n, p, q = len(A), len(B), len(B[0])
    assert all(len(ligne) == p for ligne in A)
    C = nulle(n, q)
    for i in range(n):
        for j in range(q):
            for k in range(p):
                C[i][j] += A[i][k] * B[k][j]
    return C


def copie_matrice(A):
    return [ligne[:] for ligne in A]


F = [[1, 1], [1, 0]]
assert produit(F, F) == [[2, 1], [1, 1]]
G = copie_matrice(F)
G[0][0] = 9
assert F == [[1, 1], [1, 0]] and G != deepcopy(F)

# ---------- 3. Recherche ----------

def recherche(L, x):
    for i in range(len(L)):
        if L[i] == x:
            return i
    return None


def dichotomie(L, x):
    g, d = 0, len(L)
    while g < d:
        m = (g + d) // 2
        if L[m] == x:
            return m
        elif L[m] < x:
            g = m + 1
        else:
            d = m
    return None


def nb_tours(L, x):
    g, d, t = 0, len(L), 0
    while g < d:
        t += 1
        m = (g + d) // 2
        if L[m] == x:
            return t
        elif L[m] < x:
            g = m + 1
        else:
            d = m
    return t


assert recherche([7, 2, 9, 2], 2) == 1 and recherche([], 2) is None
P = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
assert all(dichotomie(P, x) == i for i, x in enumerate(P))
assert dichotomie(P, 4) is None and dichotomie(P, 100) is None
assert nb_tours(list(range(1000000)), -1) == 20
assert max(nb_tours(list(range(1000)), x) for x in range(-1, 1001)) == 10

# ---------- 4. Tris ----------

def tri_selection(L):
    for i in range(len(L) - 1):
        k = i
        for j in range(i + 1, len(L)):
            if L[j] < L[k]:
                k = j
        L[i], L[k] = L[k], L[i]


def tri_bulles(L):
    for fin in range(len(L) - 1, 0, -1):
        echange = False
        for j in range(fin):
            if L[j] > L[j + 1]:
                L[j], L[j + 1] = L[j + 1], L[j]
                echange = True
        if not echange:
            return


def tri_insertion(L):
    for i in range(1, len(L)):
        x, j = L[i], i
        while j > 0 and L[j - 1] > x:
            L[j] = L[j - 1]
            j -= 1
        L[j] = x


def tri_comptage(L, M):
    compte = [0] * (M + 1)
    for x in L:
        compte[x] += 1
    res = []
    for v in range(M + 1):
        res += [v] * compte[v]
    return res


def est_triee(L):
    for i in range(len(L) - 1):
        if L[i] > L[i + 1]:
            return False
    return True


seed(1)
for _ in range(200):
    L = [randint(0, 30) for _ in range(randint(0, 25))]
    attendu = sorted(L)
    for tri in (tri_selection, tri_bulles, tri_insertion):
        copie = L[:]
        tri(copie)
        assert copie == attendu
    assert tri_comptage(L, 30) == attendu
assert est_triee([1, 2, 2]) and not est_triee([2, 1])


def comparaisons_insertion(L):
    L, c = L[:], 0
    for i in range(1, len(L)):
        x, j = L[i], i
        while j > 0:
            c += 1
            if L[j - 1] <= x:
                break
            L[j] = L[j - 1]
            j -= 1
        L[j] = x
    return c


assert comparaisons_insertion(list(range(100))) == 99
assert comparaisons_insertion(list(range(100, 0, -1))) == 100 * 99 // 2

print("TP 5 : tous les tests sont passés.")
