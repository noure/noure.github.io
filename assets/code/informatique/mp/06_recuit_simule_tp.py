"""TP 6 (MP) : recuit simulé. Corrigé."""
import itertools
import math
import random

F = [9, 7, 5, 6, 8, 7, 4, 2, 3, 6, 5, 1, 4, 8]


def voisins(i):
    return [j for j in (i - 1, i + 1) if 0 <= j < len(F)]


def descente(i):
    while True:
        meilleur = i
        for j in voisins(i):
            if F[j] < F[meilleur]:
                meilleur = j
        if meilleur == i:
            return i
        i = meilleur


def accepter(delta, T):
    return delta <= 0 or random.random() < math.exp(-delta / T)


def recuit(x, cout, voisin, T0, Tf, alpha, L):
    c = cout(x)
    meilleur, c_meilleur = x, c
    T = T0
    while T > Tf:
        for _ in range(L):
            y = voisin(x)
            cy = cout(y)
            if accepter(cy - c, T):
                x, c = y, cy
                if c < c_meilleur:
                    meilleur, c_meilleur = x, c
        T = alpha * T
    return meilleur, c_meilleur


# --- Voyageur de commerce
def distances(V):
    return [[math.hypot(a[0] - b[0], a[1] - b[1]) for b in V] for a in V]


def longueur(D, t):
    return sum(D[t[k - 1]][t[k]] for k in range(len(t)))


def plus_proche_voisin(D, depart=0):
    t = [depart]
    reste = set(range(len(D))) - {depart}
    while reste:
        u = t[-1]
        v = min(sorted(reste), key=lambda w: D[u][w])
        t.append(v)
        reste.remove(v)
    return t


def delta_2opt(D, t, i, j):
    n = len(t)
    a, b, c, d = t[i], t[i + 1], t[j], t[(j + 1) % n]
    return D[a][c] + D[b][d] - D[a][b] - D[c][d]


def renverser(t, i, j):
    return t[:i + 1] + t[i + 1:j + 1][::-1] + t[j + 1:]


def recuit_tsp(D, t, T0, Tf, alpha, L):
    t = t[:]
    c = longueur(D, t)
    meilleur, c_meilleur = t[:], c
    T = T0
    while T > Tf:
        for _ in range(L):
            i, j = sorted(random.sample(range(len(t)), 2))
            delta = delta_2opt(D, t, i, j)
            if accepter(delta, T):
                t[i + 1:j + 1] = t[i + 1:j + 1][::-1]
                c += delta
                if c < c_meilleur - 1e-9:
                    meilleur, c_meilleur = t[:], c
        T = alpha * T
    return meilleur, c_meilleur


# --- n reines
def conflits(p):
    n = len(p)
    total = 0
    for i in range(n):
        for j in range(i + 1, n):
            if p[i] == p[j] or abs(p[i] - p[j]) == j - i:
                total += 1
    return total


def deplacer_reine(p):
    q = p[:]
    q[random.randrange(len(q))] = random.randrange(len(q))
    return q


if __name__ == "__main__":
    # 1 à 3
    bons = [i for i in range(len(F)) if descente(i) == 11]
    print("départs menant au minimum global :", bons)
    assert bons == [10, 11, 12, 13]
    random.seed(0)
    freq = sum(accepter(2, 4) for _ in range(100000)) / 100000
    print("fréquence :", freq, "théorie :", round(math.exp(-0.5), 4))
    assert abs(freq - math.exp(-0.5)) < 0.01
    random.seed(0)
    assert recuit(0, lambda i: F[i], lambda i: random.choice(voisins(i)), 10, 0.1, 0.9, 20) == (11, 1)

    # 4 à 7
    V = [(0, 0), (2, 6), (5, 1), (6, 5), (8, 2), (3, 3), (7, 8), (1, 4)]
    D = distances(V)
    t = list(range(8))
    for i in range(8):
        for j in range(i + 1, 8):
            assert abs(longueur(D, renverser(t, i, j)) - longueur(D, t) - delta_2opt(D, t, i, j)) < 1e-9
    optimum = min((([0] + list(p)) for p in itertools.permutations(range(1, 8))),
                  key=lambda u: longueur(D, u))
    random.seed(0)
    s, c = recuit_tsp(D, t, 10, 0.05, 0.95, 100)
    print("8 villes :", s, round(c, 2), "optimum :", round(longueur(D, optimum), 2))
    assert abs(c - longueur(D, optimum)) < 1e-9 and sorted(s) == t

    # 8
    random.seed(7)
    W = [(random.randrange(101), random.randrange(101)) for _ in range(30)]
    E = distances(W)
    ppv = plus_proche_voisin(E)
    random.seed(1)
    s1, c1 = recuit_tsp(E, list(range(30)), 50, 0.1, 0.95, 500)
    random.seed(1)
    s2, c2 = recuit_tsp(E, ppv, 10, 0.1, 0.95, 500)
    print("30 villes :", round(longueur(E, ppv), 1), round(c1, 1), round(c2, 1))
    assert sorted(s1) == sorted(s2) == list(range(30))
    assert c1 < longueur(E, ppv) and c2 <= longueur(E, ppv)

    # 9 et 10
    random.seed(2)
    p, c = recuit([0] * 8, conflits, deplacer_reine, 10, 0.05, 0.9, 200)
    print("reines :", p, c)
    assert c == 0
    for alpha in (0.5, 0.9, 0.95):
        reussites = 0
        for graine in range(10):
            random.seed(graine)
            if recuit([0] * 8, conflits, deplacer_reine, 10, 0.05, alpha, 50)[1] == 0:
                reussites += 1
        print("alpha =", alpha, ":", reussites, "réussites sur 10")
    print("tous les tests passent")
