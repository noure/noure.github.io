"""TP 8 (MP) : apprentissage automatique. Corrigé complet, autonome, vérifié par des assert."""
from math import sqrt
from random import randint, random, seed

import numpy as np

# ---------- Partie 1 : distances et KNN ----------


def euclide(x, y):
    s = 0
    for j in range(len(x)):
        s += (x[j] - y[j]) ** 2
    return sqrt(s)


def manhattan(x, y):
    s = 0
    for j in range(len(x)):
        s += abs(x[j] - y[j])
    return s


def tri_indices(E, x, dist):
    D = list(range(len(E)))
    d = [dist(x, E[i]) for i in D]
    for i in range(1, len(D)):
        c = D[i]
        j = i - 1
        while j >= 0 and d[D[j]] > d[c]:
            D[j + 1] = D[j]
            j -= 1
        D[j + 1] = c
    return D


def majoritaire(L):
    effectif = {}
    for c in L:
        effectif[c] = effectif.get(c, 0) + 1
    meilleur = L[0]
    for c in L:
        if effectif[c] > effectif[meilleur]:
            meilleur = c
    return meilleur


def knn(E, F, x, k, dist=manhattan):
    D = tri_indices(E, x, dist)
    return majoritaire([F[i] for i in D[:k]])


assert manhattan((1, 1), (4, 3)) == 5
assert abs(euclide((1, 1), (4, 3)) - sqrt(13)) < 1e-12
E0 = [(1, 2), (2, 1), (2, 4), (3, 3), (5, 3), (5, 5), (6, 2), (6, 5)]
F0 = ['A', 'A', 'A', 'A', 'B', 'B', 'B', 'B']
assert tri_indices(E0, (4, 3), euclide) == [3, 4, 2, 5, 6, 1, 7, 0]
assert [knn(E0, F0, (4, 3), k, euclide) for k in (1, 3, 5)] == ['A', 'A', 'B']

# ---------- Partie 2 : évaluation ----------


def nuage(centre, n, rayon):
    """n points entiers tirés dans un carré de côté 2*rayon autour de centre."""
    return [(centre[0] + randint(-rayon, rayon), centre[1] + randint(-rayon, rayon))
            for _ in range(n)]


def jeu_de_donnees(n):
    X, Y = [], []
    for classe, centre in enumerate([(20, 20), (60, 25), (40, 55)]):
        for p in nuage(centre, n, 22):
            X.append(p)
            Y.append(classe)
    return X, Y


def matrice_confusion(reel, predit, m):
    C = [[0] * m for _ in range(m)]
    for i in range(len(reel)):
        C[reel[i]][predit[i]] += 1
    return C


def taux(C):
    bons = sum(C[i][i] for i in range(len(C)))
    total = sum(sum(ligne) for ligne in C)
    return bons / total


def evaluer(E, F, T, P, k, m):
    predit = [knn(E, F, x, k) for x in T]
    return matrice_confusion(P, predit, m)


seed(1)
E, F = jeu_de_donnees(40)
T, P = jeu_de_donnees(15)
resultats = {k: taux(evaluer(E, F, T, P, k, 3)) for k in (1, 3, 5, 7, 9, 11)}
C5 = evaluer(E, F, T, P, 5, 3)
print("taux :", {k: round(v, 3) for k, v in resultats.items()})
print("C(5) =", C5)
assert sum(map(sum, C5)) == len(T) == 45
assert [sum(l) for l in C5] == [15, 15, 15]
assert all(v > 0.7 for v in resultats.values())
assert taux(evaluer(E, F, E, F, 1, 3)) > 0.97      # évaluer sur E est trompeur

# ---------- Partie 3 : chiffres et code postal ----------

MODELES = {
    0: ["..####..", ".#....#.", ".#....#.", ".#....#.", ".#....#.", ".#....#.", ".#....#.", "..####.."],
    1: ["...##...", "..###...", "...##...", "...##...", "...##...", "...##...", "...##...", "..####.."],
    4: ["....##..", "...#.#..", "..#..#..", ".#...#..", ".######.", ".....#..", ".....#..", ".....#.."],
    7: [".######.", "......#.", ".....#..", "....#...", "...#....", "...#....", "...#....", "...#...."],
}


def image(chiffre):
    """Image 8x8 bruitée : encre entre 11 et 16, fond entre 0 et 4."""
    return np.array([[randint(11, 16) if c == '#' else randint(0, 4) for c in ligne]
                     for ligne in MODELES[chiffre]], dtype=np.uint8)


def distance_images(A, B):
    s = 0
    for i in range(8):
        for j in range(8):
            s += abs(int(A[i][j]) - int(B[i][j]))
    return s


def code_postal(E, F, M, k):
    n = 0
    for j in range(M.shape[1] // 8):
        n = 10 * n + knn(E, F, M[:, 8 * j:8 * j + 8], k, distance_images)
    return n


seed(2)
F_img = [c for c in MODELES for _ in range(10)]
E_img = [image(c) for c in F_img]
M = np.concatenate([image(c) for c in (4, 7, 0, 1, 0)], axis=1)
assert M.shape == (8, 40)
assert code_postal(E_img, F_img, M, 3) == 47010

# ---------- Partie 4 : k-moyennes ----------


def carre(x, y):
    return sum((x[j] - y[j]) ** 2 for j in range(len(x)))


def plus_proche(x, C, dist):
    g = 0
    for i in range(1, len(C)):
        if dist(x, C[i]) < dist(x, C[g]):
            g = i
    return g


def affectation(P, C, dist):
    return [plus_proche(x, C, dist) for x in P]


def mise_a_jour(P, R, C):
    nouveaux = []
    for g in range(len(C)):
        groupe = [P[i] for i in range(len(P)) if R[i] == g]
        if groupe == []:
            nouveaux.append(C[g])
        else:
            nouveaux.append(tuple(sum(x[j] for x in groupe) / len(groupe)
                                  for j in range(len(groupe[0]))))
    return nouveaux


def kmeans(P, C, N, dist=carre):
    historique = []
    for _ in range(N):
        R = affectation(P, C, dist)
        historique.append(inertie(P, R, C))
        nouveaux = mise_a_jour(P, R, C)
        if nouveaux == C:
            break
        C = nouveaux
    return affectation(P, C, dist), C, historique


def inertie(P, R, C):
    return sum(carre(P[i], C[R[i]]) for i in range(len(P)))


def initialisation(P, k):
    C = []
    while len(C) < k:
        p = P[randint(0, len(P) - 1)]
        if p not in C:
            C.append(p)
    return C


def meilleur_kmeans(P, k, essais):
    best = None
    for _ in range(essais):
        R, C, _ = kmeans(P, initialisation(P, k), 100)
        I = inertie(P, R, C)
        if best is None or I < best[0]:
            best = (I, R, C)
    return best


Q = [(0, 0), (0, 1), (4, 0), (4, 1)]
assert inertie(Q, *kmeans(Q, [Q[0], Q[1]], 100)[:2]) == 16
assert inertie(Q, *kmeans(Q, [Q[0], Q[2]], 100)[:2]) == 1

seed(3)
X = nuage((20, 20), 30, 10) + nuage((60, 25), 30, 10) + nuage((40, 55), 30, 10)
_, _, h = kmeans(X, initialisation(X, 3), 100)
assert all(h[i + 1] <= h[i] + 1e-9 for i in range(len(h) - 1))   # l'inertie décroît
courbe = {k: meilleur_kmeans(X, k, 8)[0] for k in range(1, 7)}
print("inerties :", {k: round(v) for k, v in courbe.items()})
assert all(courbe[k + 1] < courbe[k] for k in range(1, 6))
assert courbe[2] - courbe[3] > 3 * (courbe[3] - courbe[4])        # coude en k = 3

# ---------- Partie 5 : segmentation d'une image ----------


def distance_pixels(X, Y):
    return abs(X[0] - Y[0]) + abs(X[1] - Y[1]) + abs(X[2] - Y[2])


def segmentation(M, C):
    return [[plus_proche(p, C, distance_pixels) for p in ligne] for ligne in M]


def maj_centroides(M, R, C):
    k = len(C)
    somme = [[0, 0, 0] for _ in range(k)]
    n = [0] * k
    for i in range(len(M)):
        for j in range(len(M[0])):
            g = R[i][j]
            n[g] += 1
            for q in range(3):
                somme[g][q] += M[i][j][q]
    return [C[g] if n[g] == 0 else [s // n[g] for s in somme[g]] for g in range(k)]


def kmeans_image(M, C, N):
    for _ in range(N):
        R = segmentation(M, C)
        nouveaux = maj_centroides(M, R, C)
        if nouveaux == C:
            break
        C = nouveaux
    return segmentation(M, C), C


def recoloration(R, C):
    return [[C[g] for g in ligne] for ligne in R]


def bruit(couleur):
    return [couleur[q] + int(random() * 11) - 5 for q in range(3)]


seed(4)
CIEL, HERBE, SOLEIL = [80, 150, 230], [60, 170, 70], [240, 210, 60]
IMG = [[bruit(SOLEIL if i < 2 and j > 8 else CIEL if i < 5 else HERBE) for j in range(12)]
       for i in range(8)]
R, C = kmeans_image(IMG, [IMG[0][0][:], IMG[7][0][:], IMG[0][11][:]], 50)
assert R[0][0] == 0 and R[7][5] == 1 and R[0][11] == 2
for couleur, centre in zip((CIEL, HERBE, SOLEIL), C):
    assert distance_pixels(couleur, centre) <= 8
assert recoloration(R, C)[0][0] == C[0]
print("centroïdes :", C)

print("TP 8 : tous les tests passent.")
