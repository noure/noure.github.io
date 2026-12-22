"""TP 3 (MP) : arbres binaires, arbres binaires de recherche, tas. Corrigé."""
import heapq
import math
import random
from collections import deque


# --- Mesures et parcours
def taille(A):
    if A == []:
        return 0
    return 1 + taille(A[1]) + taille(A[2])


def hauteur(A):
    if A == []:
        return -1
    return 1 + max(hauteur(A[1]), hauteur(A[2]))


def nb_feuilles(A):
    if A == []:
        return 0
    if A[1] == [] and A[2] == []:
        return 1
    return nb_feuilles(A[1]) + nb_feuilles(A[2])


def profondeur(A, x):
    if A == []:
        return -1
    if A[0] == x:
        return 0
    for fils in (A[1], A[2]):
        p = profondeur(fils, x)
        if p >= 0:
            return p + 1
    return -1


def prefixe(A, L):
    if A != []:
        L.append(A[0])
        prefixe(A[1], L)
        prefixe(A[2], L)
    return L


def infixe(A, L):
    if A != []:
        infixe(A[1], L)
        L.append(A[0])
        infixe(A[2], L)
    return L


def postfixe(A, L):
    if A != []:
        postfixe(A[1], L)
        postfixe(A[2], L)
        L.append(A[0])
    return L


def prefixe_pile(A):
    L, pile = [], [A]
    while pile:
        B = pile.pop()
        if B != []:
            L.append(B[0])
            pile.append(B[2])
            pile.append(B[1])
    return L


def largeur(A):
    L, file = [], deque([A])
    while file:
        B = file.popleft()
        if B != []:
            L.append(B[0])
            file.append(B[1])
            file.append(B[2])
    return L


# --- Arbres binaires de recherche
def inserer(A, x):
    if A == []:
        A.extend([x, [], []])
    elif x < A[0]:
        inserer(A[1], x)
    elif x > A[0]:
        inserer(A[2], x)


def creer_abr(valeurs):
    A = []
    for x in valeurs:
        inserer(A, x)
    return A


def rechercher(A, x):
    while A != []:
        if x == A[0]:
            return True
        A = A[1] if x < A[0] else A[2]
    return False


def minimum(A):
    while A[1] != []:
        A = A[1]
    return A[0]


def maximum(A):
    while A[2] != []:
        A = A[2]
    return A[0]


def est_abr(A, inf=float("-inf"), sup=float("inf")):
    if A == []:
        return True
    x = A[0]
    return inf < x < sup and est_abr(A[1], inf, x) and est_abr(A[2], x, sup)


def supprimer(A, x):
    if A == []:
        return []
    r, g, d = A
    if x < r:
        return [r, supprimer(g, x), d]
    if x > r:
        return [r, g, supprimer(d, x)]
    if g == []:
        return d
    if d == []:
        return g
    m = minimum(d)
    return [m, g, supprimer(d, m)]


# --- Tas max (le compteur sert à la question 8)
COMPARAISONS = 0


def tamiser(T, i, n):
    global COMPARAISONS
    while 2 * i + 1 < n:
        f = 2 * i + 1
        if f + 1 < n:
            COMPARAISONS += 1
            if T[f + 1] > T[f]:
                f = f + 1
        COMPARAISONS += 1
        if T[i] >= T[f]:
            return
        T[i], T[f] = T[f], T[i]
        i = f


def monter(T, i):
    while i > 0 and T[i] > T[(i - 1) // 2]:
        p = (i - 1) // 2
        T[i], T[p] = T[p], T[i]
        i = p


def inserer_tas(T, x):
    T.append(x)
    monter(T, len(T) - 1)


def extraire_max(T):
    m = T[0]
    dernier = T.pop()
    if T:
        T[0] = dernier
        tamiser(T, 0, len(T))
    return m


def est_tas(T):
    for i in range(1, len(T)):
        if T[(i - 1) // 2] < T[i]:
            return False
    return True


def construire_tas(T):
    n = len(T)
    for i in range(n // 2 - 1, -1, -1):
        tamiser(T, i, n)


def tri_par_tas(T):
    construire_tas(T)
    for fin in range(len(T) - 1, 0, -1):
        T[0], T[fin] = T[fin], T[0]
        tamiser(T, 0, fin)


# --- File de priorité : (-gravité, numéro d'arrivée, nom)
def arriver(file, gravite, nom):
    numero = file[1]
    heapq.heappush(file[0], (-gravite, numero, nom))
    file[1] = numero + 1


def soigner(file):
    return heapq.heappop(file[0])[2]


# --- Tests
if __name__ == "__main__":
    random.seed(1)
    A = creer_abr([8, 3, 10, 1, 6, 14, 4, 7, 13])
    assert A == [8, [3, [1, [], []], [6, [4, [], []], [7, [], []]]],
                 [10, [], [14, [13, [], []], []]]]
    assert (taille(A), hauteur(A), nb_feuilles(A)) == (9, 3, 4)
    assert profondeur(A, 7) == 3 and profondeur(A, 99) == -1
    assert prefixe(A, []) == [8, 3, 1, 6, 4, 7, 10, 14, 13]
    assert infixe(A, []) == [1, 3, 4, 6, 7, 8, 10, 13, 14]
    assert postfixe(A, []) == [1, 4, 7, 6, 3, 13, 14, 10, 8]
    assert prefixe_pile(A) == prefixe(A, [])
    assert largeur(A) == [8, 3, 10, 1, 6, 14, 4, 7, 13]
    assert rechercher(A, 7) and not rechercher(A, 5)
    assert (minimum(A), maximum(A)) == (1, 14)
    assert est_abr(A) and not est_abr([5, [3, [], [9, [], []]], []])
    for x in infixe(A, []):
        B = supprimer(A, x)
        assert est_abr(B) and infixe(B, []) == [y for y in infixe(A, []) if y != x]

    n = 500
    valeurs = list(range(1, n + 1))
    h_triee = hauteur(creer_abr(valeurs))
    random.shuffle(valeurs)
    h_melange = hauteur(creer_abr(valeurs))
    print("hauteurs :", h_triee, h_melange, math.floor(math.log2(n)))
    assert h_triee == n - 1 and math.floor(math.log2(n)) <= h_melange < 40
    # n = 10**5 valeurs triées dépasserait la profondeur de récursion de Python

    H = [16, 14, 10, 8, 7, 9, 3]
    inserer_tas(H, 15)
    assert H == [16, 15, 10, 14, 7, 9, 3, 8]
    assert extraire_max(H) == 16 and H == [15, 14, 10, 8, 7, 9, 3]
    for _ in range(300):
        L = [random.randrange(50) for _ in range(random.randrange(40))]
        T = L[:]
        construire_tas(T)
        assert est_tas(T)
        T = L[:]
        tri_par_tas(T)
        assert T == sorted(L)
        T = []
        for x in L:
            inserer_tas(T, x)
        assert [extraire_max(T) for _ in L] == sorted(L, reverse=True)

    for n in (1000, 2000):
        T = [random.random() for _ in range(n)]
        COMPARAISONS = 0
        tri_par_tas(T)
        borne = 2 * n * math.log2(n)
        print("n =", n, "comparaisons :", COMPARAISONS, "borne :", round(borne))
        assert COMPARAISONS <= borne

    file = [[], 0]
    for gravite, nom in [(2, "Amine"), (5, "Sara"), (2, "Lina"), (4, "Omar")]:
        arriver(file, gravite, nom)
    assert [soigner(file) for _ in range(4)] == ["Sara", "Omar", "Amine", "Lina"]
    print("tous les tests passent")
