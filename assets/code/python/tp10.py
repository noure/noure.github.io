"""TP 10 -- Graphes : parcours en largeur, en profondeur, Dijkstra."""
import heapq
from collections import deque


# --- Q1. Construction
def graphe(aretes, oriente=False):
    G = {}
    for u, v in aretes:
        G.setdefault(u, []).append(v)
        G.setdefault(v, [])
        if not oriente:
            G[v].append(u)
    return G


# --- Q2. Parcours en largeur
def bfs(G, s):
    dist, pere = {s: 0}, {s: None}
    file = deque([s])
    while file:
        u = file.popleft()
        for v in G[u]:
            if v not in dist:
                dist[v], pere[v] = dist[u] + 1, u
                file.append(v)
    return dist, pere


# --- Q3. Reconstruction d'un chemin
def chemin(pere, t):
    if t not in pere:
        return None
    c = []
    while t is not None:
        c.append(t)
        t = pere[t]
    return c[::-1]


# --- Q4. Composantes connexes (parcours avec une pile)
def composantes(G):
    vus, res = set(), []
    for s in G:
        if s in vus:
            continue
        comp, pile = [], [s]
        vus.add(s)
        while pile:
            u = pile.pop()
            comp.append(u)
            for v in G[u]:
                if v not in vus:
                    vus.add(v)
                    pile.append(v)
        res.append(sorted(comp))
    return res


# --- Q5. Graphe biparti
def biparti(G):
    couleur = {}
    for s in G:
        if s in couleur:
            continue
        couleur[s], file = 0, deque([s])
        while file:
            u = file.popleft()
            for v in G[u]:
                if v not in couleur:
                    couleur[v] = 1 - couleur[u]
                    file.append(v)
                elif couleur[v] == couleur[u]:
                    return None
    return couleur


# --- Q6. Tri topologique avec détection de cycle
def tri_topologique(G):
    etat, ordre = {u: 0 for u in G}, []

    def visite(u):
        etat[u] = 1                      # en cours
        for v in G[u]:
            if etat[v] == 1:
                raise ValueError(f"cycle passant par {v}")
            if etat[v] == 0:
                visite(v)
        etat[u] = 2                      # terminé
        ordre.append(u)

    for u in G:
        if etat[u] == 0:
            visite(u)
    return ordre[::-1]


# --- Q7. Dijkstra
def dijkstra(G, s):
    """G[u] : liste de couples (v, poids), poids >= 0."""
    dist, pere = {s: 0}, {s: None}
    finis, tas = set(), [(0, s)]
    while tas:
        d, u = heapq.heappop(tas)
        if u in finis:
            continue
        finis.add(u)
        for v, w in G[u]:
            if v not in dist or d + w < dist[v]:
                dist[v], pere[v] = d + w, u
                heapq.heappush(tas, (dist[v], v))
    return dist, pere


# --- Q8. Labyrinthe
LABY = ["#############",
        "#D..#.......#",
        "#.#.#.#####.#",
        "#.#...#...#.#",
        "#.#####.#.#.#",
        "#.......#...#",
        "#.#########.#",
        "#.....#....A#",
        "#############"]


def resout_laby(laby):
    G, s, t = {}, None, None
    for i, ligne in enumerate(laby):
        for j, c in enumerate(ligne):
            if c == "#":
                continue
            if c == "D":
                s = (i, j)
            if c == "A":
                t = (i, j)
            voisins = ((i+1, j), (i-1, j), (i, j+1), (i, j-1))
            G[i, j] = [(a, b) for a, b in voisins if laby[a][b] != "#"]
    return chemin(bfs(G, s)[1], t)


if __name__ == "__main__":
    G = graphe([("A", "B"), ("A", "C"), ("B", "D"), ("C", "D"), ("D", "E"), ("F", "G")])
    print("Q1")
    for s, voisins in G.items():
        print("  ", s, voisins)
    dist, pere = bfs(G, "A")
    print("Q2", dist)
    print("Q3", chemin(pere, "E"), chemin(pere, "G"))
    print("Q4", composantes(G))
    carre = graphe([(0, 1), (1, 2), (2, 3), (3, 0)])
    tri = graphe([(0, 1), (1, 2), (2, 0)])
    print("Q5", biparti(carre), biparti(tri))
    cours = graphe([("logique", "suites"), ("suites", "limites"),
                    ("limites", "dérivation"), ("dérivation", "intégration"),
                    ("logique", "arithmétique"), ("intégration", "EDO")], oriente=True)
    print("Q6")
    for k, c in enumerate(tri_topologique(cours), 1):
        print(f"   {k}. {c}")
    try:
        tri_topologique(graphe([(1, 2), (2, 3), (3, 1)], oriente=True))
    except ValueError as err:
        print("   erreur :", err)
    P = {"A": [("B", 4), ("C", 1)], "B": [("E", 4)], "C": [("B", 2), ("D", 4)],
         "D": [("E", 1)], "E": []}
    dist, pere = dijkstra(P, "A")
    print("Q7", dist, chemin(pere, "E"))
    c = resout_laby(LABY)
    print(f"Q8 longueur du plus court chemin : {len(c) - 1}")
    dessin = [list(l) for l in LABY]
    for i, j in c[1:-1]:
        dessin[i][j] = "o"
    for l in dessin:
        print("  ", "".join(l))
