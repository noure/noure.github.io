"""TP 7 (MP) : graphes. Corrigé complet, autonome, vérifié par des assert."""
from collections import deque
from heapq import heappush, heappop
from math import inf

# ---------- Partie 1 : représentations ----------

def liste_adjacence(sommets, aretes, oriente=False):
    G = {s: [] for s in sommets}
    for u, v in aretes:
        G[u].append(v)
        if not oriente:
            G[v].append(u)
    return G


def matrice_adjacence(n, aretes, oriente=False):
    M = [[0] * n for _ in range(n)]
    for u, v in aretes:
        M[u][v] = 1
        if not oriente:
            M[v][u] = 1
    return M


def voisins(M, i):
    return [j for j in range(len(M)) if M[i][j] == 1]


def ajouter_arete(G, u, v):
    if u != v and v not in G[u]:
        G[u].append(v)
        G[v].append(u)


def supprimer_arete(G, u, v):
    if v in G[u]:
        G[u].remove(v)
        G[v].remove(u)


def degres_orientes(G):
    sortant = {s: len(G[s]) for s in G}
    entrant = {s: 0 for s in G}
    for s in G:
        for t in G[s]:
            entrant[t] += 1
    return entrant, sortant


ARETES = [(0, 1), (0, 2), (1, 3), (2, 3), (2, 4), (3, 5), (4, 5), (6, 7)]
G = liste_adjacence(range(8), ARETES)
M = matrice_adjacence(8, ARETES)

assert G[2] == [0, 3, 4]
assert voisins(M, 3) == [1, 2, 5]
assert sum(len(G[s]) for s in G) == 2 * len(ARETES)
H = liste_adjacence(range(8), ARETES)
ajouter_arete(H, 0, 5)
ajouter_arete(H, 0, 5)
assert H[0] == [1, 2, 5] and H[5] == [3, 4, 0]
supprimer_arete(H, 0, 5)
assert H == G
assert degres_orientes({0: [1, 2], 1: [2], 2: []}) == ({0: 0, 1: 1, 2: 2}, {0: 2, 1: 1, 2: 0})

# ---------- Partie 2 : parcours ----------

def parcours_largeur(G, depart):
    dist = {depart: 0}
    parent = {depart: None}
    ordre = []
    file = deque([depart])
    while file:
        s = file.popleft()
        ordre.append(s)
        for t in G[s]:
            if t not in dist:
                dist[t] = dist[s] + 1
                parent[t] = s
                file.append(t)
    return ordre, dist, parent


def chemin(parent, arrivee):
    if arrivee not in parent:
        return None
    C = []
    s = arrivee
    while s is not None:
        C.append(s)
        s = parent[s]
    C.reverse()
    return C


def parcours_profondeur(G, depart, vus=None):
    if vus is None:
        vus = []
    vus.append(depart)
    for t in G[depart]:
        if t not in vus:
            parcours_profondeur(G, t, vus)
    return vus


def profondeur_pile(G, depart):
    vus = set()
    ordre = []
    pile = [depart]
    while pile:
        s = pile.pop()
        if s not in vus:
            vus.add(s)
            ordre.append(s)
            for t in reversed(G[s]):
                if t not in vus:
                    pile.append(t)
    return ordre


ordre, dist, parent = parcours_largeur(G, 0)
assert ordre == [0, 1, 2, 3, 4, 5]
assert dist == {0: 0, 1: 1, 2: 1, 3: 2, 4: 2, 5: 3}
assert chemin(parent, 5) == [0, 1, 3, 5]
assert chemin(parent, 7) is None
assert parcours_profondeur(G, 0) == [0, 1, 3, 2, 4, 5]
assert profondeur_pile(G, 0) == [0, 1, 3, 2, 4, 5]

# ---------- Partie 3 : connexité et cycles ----------

def composantes(G):
    vus = set()
    liste = []
    for s in G:
        if s not in vus:
            comp = parcours_largeur(G, s)[0]
            vus.update(comp)
            liste.append(comp)
    return liste


def est_connexe(G):
    return len(composantes(G)) <= 1


def a_un_cycle(G):
    """Graphe non orienté."""
    vus = set()

    def visite(s, pere):
        vus.add(s)
        for t in G[s]:
            if t not in vus:
                if visite(t, s):
                    return True
            elif t != pere:
                return True
        return False

    for s in G:
        if s not in vus and visite(s, None):
            return True
    return False


def a_un_circuit(G):
    """Graphe orienté. 0 : non vu, 1 : en cours, 2 : terminé."""
    etat = {s: 0 for s in G}

    def visite(s):
        etat[s] = 1
        for t in G[s]:
            if etat[t] == 1:
                return True
            if etat[t] == 0 and visite(t):
                return True
        etat[s] = 2
        return False

    for s in G:
        if etat[s] == 0 and visite(s):
            return True
    return False


assert composantes(G) == [[0, 1, 2, 3, 4, 5], [6, 7]]
assert not est_connexe(G)
assert a_un_cycle(G)
assert not a_un_cycle({0: [1], 1: [0, 2], 2: [1]})
assert not a_un_circuit({0: [1, 2], 1: [2], 2: []})
assert a_un_circuit({0: [1], 1: [2], 2: [0]})

# ---------- Partie 4 : Dijkstra et A* ----------

def dijkstra(G, depart):
    dist = {depart: 0}
    parent = {depart: None}
    traites = set()
    tas = [(0, depart)]
    while tas:
        d, s = heappop(tas)
        if s not in traites:
            traites.add(s)
            for t, poids in G[s]:
                nd = d + poids
                if t not in dist or nd < dist[t]:
                    dist[t] = nd
                    parent[t] = s
                    heappush(tas, (nd, t))
    return dist, parent


R = {'A': [('B', 4), ('C', 1)], 'B': [('D', 1)],
     'C': [('B', 2), ('D', 5), ('E', 8)], 'D': [('E', 3)], 'E': []}
dist, parent = dijkstra(R, 'A')
assert dist == {'A': 0, 'B': 3, 'C': 1, 'D': 4, 'E': 7}
assert chemin(parent, 'E') == ['A', 'C', 'B', 'D', 'E']

GRILLE = ["......",
          ".####.",
          "....#.",
          ".##.#.",
          "......"]


def voisins_grille(grille, case):
    i, j = case
    for di, dj in ((-1, 0), (0, 1), (1, 0), (0, -1)):
        a, b = i + di, j + dj
        if 0 <= a < len(grille) and 0 <= b < len(grille[0]) and grille[a][b] == '.':
            yield (a, b)


def astar(grille, depart, arrivee, h):
    dist = {depart: 0}
    parent = {depart: None}
    tas = [(h(depart), h(depart), depart)]
    extraits = []
    while tas:
        f, hs, s = heappop(tas)
        if f - hs > dist[s]:
            continue                      # entrée périmée
        extraits.append(s)
        if s == arrivee:
            return dist[s], chemin(parent, s), extraits
        for t in voisins_grille(grille, s):
            nd = dist[s] + 1
            if t not in dist or nd < dist[t]:
                dist[t] = nd
                parent[t] = s
                heappush(tas, (nd + h(t), h(t), t))
    return inf, None, extraits


ARRIVEE = (2, 5)


def manhattan(case):
    return abs(case[0] - ARRIVEE[0]) + abs(case[1] - ARRIVEE[1])


d1, c1, e1 = astar(GRILLE, (2, 0), ARRIVEE, lambda s: 0)
d2, c2, e2 = astar(GRILLE, (2, 0), ARRIVEE, manhattan)
assert d1 == d2 == 9
assert len(c1) == len(c2) == 10
assert len(e2) < len(e1)

# ---------- Partie 5 : coloration ----------

def coloration_gloutonne(G, ordre):
    couleur = {}
    for s in ordre:
        interdites = {couleur[t] for t in G[s] if t in couleur}
        c = 0
        while c in interdites:
            c += 1
        couleur[s] = c
    return couleur


def est_coloration(G, couleur):
    return all(couleur[s] != couleur[t] for s in G for t in G[s])


def welsh_powell(G):
    ordre = sorted(G, key=lambda s: len(G[s]), reverse=True)
    return coloration_gloutonne(G, ordre)


ARETES_C = [('a1', 'b2'), ('a1', 'b3'), ('a2', 'b1'), ('a2', 'b3'), ('a3', 'b1'), ('a3', 'b2')]
C = liste_adjacence(['a1', 'b1', 'a2', 'b2', 'a3', 'b3'], ARETES_C)
c_alterne = coloration_gloutonne(C, ['a1', 'b1', 'a2', 'b2', 'a3', 'b3'])
c_groupe = coloration_gloutonne(C, ['a1', 'a2', 'a3', 'b1', 'b2', 'b3'])
assert est_coloration(C, c_alterne) and max(c_alterne.values()) + 1 == 3
assert est_coloration(C, c_groupe) and max(c_groupe.values()) + 1 == 2
assert est_coloration(G, welsh_powell(G))

# ---------- Partie 6 : Floyd-Warshall ----------

def floyd_warshall(P):
    n = len(P)
    D = [ligne[:] for ligne in P]
    suivant = [[j if P[i][j] != inf else None for j in range(n)] for i in range(n)]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if D[i][k] + D[k][j] < D[i][j]:
                    D[i][j] = D[i][k] + D[k][j]
                    suivant[i][j] = suivant[i][k]
    return D, suivant


def chemin_fw(suivant, i, j):
    if suivant[i][j] is None:
        return None
    C = [i]
    while i != j:
        i = suivant[i][j]
        C.append(i)
    return C


P = [[0, 3, inf, 7],
     [8, 0, 2, inf],
     [5, inf, 0, 1],
     [2, inf, inf, 0]]
D, suivant = floyd_warshall(P)
assert D == [[0, 3, 5, 6], [5, 0, 2, 3], [3, 6, 0, 1], [2, 5, 7, 0]]
assert chemin_fw(suivant, 1, 0) == [1, 2, 3, 0]

# Recoupement : Floyd-Warshall = Dijkstra lancé depuis chaque sommet
Q = {i: [(j, P[i][j]) for j in range(4) if i != j and P[i][j] != inf] for i in range(4)}
for i in range(4):
    d = dijkstra(Q, i)[0]
    assert [d[j] for j in range(4)] == D[i]

print("largeur      :", parcours_largeur(G, 0)[0])
print("profondeur   :", parcours_profondeur(G, 0))
print("composantes  :", composantes(G))
print("Dijkstra     :", dijkstra(R, 'A')[0])
print("extraits sans heuristique :", len(e1), "; avec Manhattan :", len(e2))
print("coloration   :", c_alterne)
print("Floyd        :", D)
