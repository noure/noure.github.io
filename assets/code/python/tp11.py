"""TP 11 -- Tris et complexité : on compte les comparaisons."""
import random
from math import log2

comparaisons = 0


def inf(x, y):
    """Test x < y, comptabilisé."""
    global comparaisons
    comparaisons += 1
    return x < y


# --- Q1. Tri par sélection (en place)
def tri_selection(L):
    n = len(L)
    for i in range(n - 1):
        m = i
        for j in range(i + 1, n):
            if inf(L[j], L[m]):
                m = j
        L[i], L[m] = L[m], L[i]
    return L


# --- Q2. Tri par insertion (en place)
def tri_insertion(L):
    for i in range(1, len(L)):
        x, j = L[i], i
        while j > 0 and inf(x, L[j - 1]):
            L[j] = L[j - 1]
            j -= 1
        L[j] = x
    return L


# --- Q3. Tri fusion
def fusion(A, B):
    res, i, j = [], 0, 0
    while i < len(A) and j < len(B):
        if inf(B[j], A[i]):
            res.append(B[j])
            j += 1
        else:
            res.append(A[i])
            i += 1
    return res + A[i:] + B[j:]


def tri_fusion(L):
    if len(L) <= 1:
        return L[:]
    m = len(L) // 2
    return fusion(tri_fusion(L[:m]), tri_fusion(L[m:]))


# --- Q4. Tri rapide (partition de Lomuto, pivot aléatoire)
def tri_rapide(L, rng):
    def tri(g, d):
        if d - g <= 1:
            return
        k = rng.randrange(g, d)
        L[k], L[d - 1] = L[d - 1], L[k]
        p, i = L[d - 1], g
        for j in range(g, d - 1):
            if inf(L[j], p):
                L[i], L[j] = L[j], L[i]
                i += 1
        L[i], L[d - 1] = L[d - 1], L[i]
        tri(g, i)
        tri(i + 1, d)
    tri(0, len(L))
    return L


# --- Q7. Tri par comptage
def tri_comptage(L, K):
    c = [0] * K
    for x in L:
        c[x] += 1
    return [v for v in range(K) for _ in range(c[v])]


# --- Q8. Nombre d'inversions en O(n log n)
def inversions(L):
    if len(L) <= 1:
        return L[:], 0
    m = len(L) // 2
    A, a = inversions(L[:m])
    B, b = inversions(L[m:])
    res, i, j, t = [], 0, 0, a + b
    while i < len(A) and j < len(B):
        if B[j] < A[i]:
            res.append(B[j])
            j += 1
            t += len(A) - i
        else:
            res.append(A[i])
            i += 1
    return res + A[i:] + B[j:], t


def mesure(tri, L):
    global comparaisons
    comparaisons = 0
    R = tri(list(L))
    assert R == sorted(L)
    return comparaisons


if __name__ == "__main__":
    rng = random.Random(39)
    tris = [("sélection", tri_selection), ("insertion", tri_insertion),
            ("fusion", tri_fusion), ("rapide", lambda L: tri_rapide(L, rng))]
    print("Q5")
    print(f"{'n':>5} " + " ".join(f"{nom:>10}" for nom, _ in tris) + f" {'n log2 n':>9}")
    for n in (250, 500, 1000, 2000, 4000):
        L = [rng.random() for _ in range(n)]
        cs = [mesure(t, L) for _, t in tris]
        print(f"{n:5} " + " ".join(f"{c:10}" for c in cs) + f" {n * log2(n):9.0f}")
    n = 2000
    croissante = list(range(n))
    print("Q6 insertion, liste triée        :", mesure(tri_insertion, croissante))
    print("   insertion, liste décroissante :", mesure(tri_insertion, croissante[::-1]))
    print("   fusion, liste triée           :", mesure(tri_fusion, croissante))
    print("Q7", tri_comptage([3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5], 10))
    L = [rng.randrange(1000) for _ in range(400)]
    brut = sum(L[i] > L[j] for i in range(400) for j in range(i + 1, 400))
    print("Q8", inversions(L)[1], brut)
    print("   liste décroissante de taille 10**5 :", inversions(list(range(10**5, 0, -1)))[1])
    notes = [("Amine", 14), ("Lina", 17), ("Omar", 14), ("Sara", 17), ("Yanis", 9)]
    print("Q9", sorted(notes, key=lambda e: -e[1]))
