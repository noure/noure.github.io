"""TP 9 (MP) : théorie des jeux. Corrigé complet, autonome, vérifié par des assert."""
from collections import deque
from random import choice, seed

# ---------- Partie 1 : arène des allumettes ----------


def allumettes(n, prises=(1, 2)):
    G, proprio = {}, {}
    for r in range(n + 1):
        for j in (1, 2):
            G[(r, j)] = [(r - p, 3 - j) for p in prises if p <= r]
            proprio[(r, j)] = j
    return G, proprio


def est_biparti(G, proprio):
    return all(proprio[s] != proprio[t] for s in G for t in G[s])


G, qui = allumettes(4)
assert est_biparti(G, qui)
assert G[(4, 1)] == [(3, 2), (2, 2)]
assert G[(0, 2)] == []

# ---------- Partie 2 : attracteurs ----------


def attracteur_naif(G, proprio, F, j):
    A = set(F)
    while True:
        nouveaux = set()
        for s in G:
            if s not in A and G[s]:
                if proprio[s] == j:
                    if any(t in A for t in G[s]):
                        nouveaux.add(s)
                elif all(t in A for t in G[s]):
                    nouveaux.add(s)
        if not nouveaux:
            return A
        A = A | nouveaux


def attracteur(G, proprio, F, j):
    pred = {s: [] for s in G}
    for s in G:
        for t in G[s]:
            pred[t].append(s)
    reste = {s: len(G[s]) for s in G}
    rang = {s: 0 for s in F}
    strategie = {}
    file = deque(F)
    while file:
        t = file.popleft()
        for s in pred[t]:
            if s in rang:
                continue
            if proprio[s] == j:
                strategie[s] = t
            else:
                reste[s] -= 1
                if reste[s] > 0:
                    continue
            rang[s] = rang[t] + 1
            file.append(s)
    return rang, strategie


def eviter(G, proprio, A, j):
    """Stratégie de l'adversaire de j : rester hors de l'attracteur A."""
    sigma = {}
    for s in G:
        if proprio[s] != j and s not in A:
            for t in G[s]:
                if t not in A:
                    sigma[s] = t
                    break
    return sigma


H = {'a': ['p', 'q'], 'p': ['b', 'c'], 'q': ['b', 'a'], 'b': ['r', 'p'],
     'c': ['r', 's'], 'r': ['f'], 's': ['f', 'd'], 'd': ['s'], 'f': []}
quiH = {s: (2 if s in 'pqrs' else 1) for s in H}
rang, sigma = attracteur(H, quiH, ['f'], 1)
assert set(rang) == attracteur_naif(H, quiH, ['f'], 1) == set('abcfpqr')
assert rang == {'f': 0, 'r': 1, 'b': 2, 'c': 2, 'p': 3, 'a': 4, 'q': 5}
assert sigma == {'b': 'r', 'c': 'r', 'a': 'p'}
assert eviter(H, quiH, rang, 1) == {'s': 'd'}

for n in range(1, 30):
    G, qui = allumettes(n)
    rang, _ = attracteur(G, qui, [(0, 2)], 1)
    assert ((n, 1) in rang) == (n % 3 != 0)
    assert set(rang) == attracteur_naif(G, qui, [(0, 2)], 1)

# ---------- Partie 3 : jouer ----------


def partie(G, proprio, s, strategie1, strategie2):
    """Déroule la partie ; une stratégie est une fonction état -> successeur."""
    histoire = [s]
    while G[s]:
        s = strategie1(s) if proprio[s] == 1 else strategie2(s)
        histoire.append(s)
    return histoire


seed(5)
G, qui = allumettes(20)
_, sigma = attracteur(G, qui, [(0, 2)], 1)
for _ in range(200):
    h = partie(G, qui, (20, 1), lambda s: sigma.get(s, G[s][0]), lambda s: choice(G[s]))
    assert h[-1] == (0, 2)
print("exemple de partie :", [r for r, _ in partie(G, qui, (7, 1), sigma.get, lambda s: G[s][0])])

# ---------- Partie 4 : min-max ----------


def minmax(s, d, est_max, successeurs, h):
    succ = successeurs(s)
    if d == 0 or not succ:
        return h(s)
    valeurs = [minmax(t, d - 1, not est_max, successeurs, h) for t in succ]
    return max(valeurs) if est_max else min(valeurs)


def meilleur_coup(s, d, est_max, successeurs, h):
    meilleur, choix = None, None
    for t in successeurs(s):
        v = minmax(t, d - 1, not est_max, successeurs, h)
        if meilleur is None or (v > meilleur if est_max else v < meilleur):
            meilleur, choix = v, t
    return choix, meilleur


ARBRE = {'r': ['A', 'B', 'C'], 'A': [4, 9, 7], 'B': [2, 8, 6], 'C': [5, 1, 3]}
assert meilleur_coup('r', 2, True, lambda s: ARBRE.get(s, []), lambda s: s) == ('A', 4)

# ---------- Partie 5 : morpion ----------
# Un plateau est une chaîne de 9 caractères : 'X', 'O' ou '.'

LIGNES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]
VIDE = "." * 9


def gagnant(p):
    for a, b, c in LIGNES:
        if p[a] != '.' and p[a] == p[b] == p[c]:
            return p[a]
    return None


def trait(p):
    return 'X' if p.count('X') == p.count('O') else 'O'


def coups(p):
    if gagnant(p):
        return []
    j = trait(p)
    return [p[:i] + j + p[i + 1:] for i in range(9) if p[i] == '.']


def heuristique(p):
    g = gagnant(p)
    if g:
        return 100 if g == 'X' else -100
    ouvertes_x = sum(all(p[i] != 'O' for i in L) for L in LIGNES)
    ouvertes_o = sum(all(p[i] != 'X' for i in L) for L in LIGNES)
    return ouvertes_x - ouvertes_o


def pose(i, j='X', p=VIDE):
    return p[:i] + j + p[i + 1:]


assert [heuristique(pose(i)) for i in (4, 0, 1)] == [4, 3, 2]
assert heuristique(VIDE) == 0
assert [minmax(pose(i), 1, False, coups, heuristique) for i in (4, 0, 1)] == [1, -1, -2]
assert meilleur_coup(VIDE, 2, True, coups, heuristique) == (pose(4), 1)


def valeur_exacte(p, memo):
    if p not in memo:
        succ = coups(p)
        if not succ:
            memo[p] = {'X': 1, 'O': -1, None: 0}[gagnant(p)]
        else:
            v = [valeur_exacte(t, memo) for t in succ]
            memo[p] = max(v) if trait(p) == 'X' else min(v)
    return memo[p]


memo = {}
assert valeur_exacte(VIDE, memo) == 0          # match nul avec un jeu parfait
print("positions explorées :", len(memo))


def joue(p, d):
    est_max = trait(p) == 'X'
    return meilleur_coup(p, d, est_max, coups, heuristique)[0]


# O joue au hasard, X par min-max à profondeur 3 : X ne perd jamais sur 100 parties
seed(6)
bilan = {'X': 0, 'O': 0, None: 0}
for _ in range(100):
    p = VIDE
    while coups(p):
        p = joue(p, 3) if trait(p) == 'X' else choice(coups(p))
    bilan[gagnant(p)] += 1
print("bilan X / O / nul :", bilan['X'], bilan['O'], bilan[None])
assert bilan['O'] == 0 and sum(bilan.values()) == 100

# ---------- Partie 6 : attracteur sur le morpion ----------


def graphe_morpion():
    G, vus = {}, deque([VIDE])
    while vus:
        p = vus.popleft()
        if p not in G:
            G[p] = coups(p)
            vus.extend(G[p])
    return G


GM = graphe_morpion()
quiM = {p: (1 if trait(p) == 'X' else 2) for p in GM}
FX = [p for p in GM if gagnant(p) == 'X']
AX, _ = attracteur(GM, quiM, FX, 1)
assert VIDE not in AX                          # X ne peut pas forcer la victoire
assert all((p in AX) == (valeur_exacte(p, memo) == 1) for p in GM)
print("positions :", len(GM), "; gagnantes pour X :", len(AX))

print("TP 9 : tous les tests passent.")
