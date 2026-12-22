"""TP 4 (MP) : algorithmes gloutons -- corrigé."""
import random


# 1. Rendu de monnaie
def rendu_glouton(pieces, S):
    rendu = []
    for v in sorted(pieces, reverse=True):
        while S >= v:
            rendu.append(v)
            S -= v
    return rendu


def nb_optimal(pieces, S):
    if S == 0:
        return 0
    return 1 + min(nb_optimal(pieces, S - v) for v in pieces if v <= S)


def contre_exemple(pieces, borne):
    for S in range(1, borne + 1):
        if len(rendu_glouton(pieces, S)) > nb_optimal(pieces, S):
            return S
    return None


assert rendu_glouton([200, 100, 50, 20, 10, 5, 2, 1], 289) == [200, 50, 20, 10, 5, 2, 2]
assert contre_exemple([1, 2, 5, 10], 25) is None
assert contre_exemple([1, 3, 4], 20) == 6
assert contre_exemple([1, 4, 6], 20) == 8


# 2. Sac à dos
def sac_binaire_glouton(objets, P):
    ordre = sorted(objets, key=lambda o: o[1] / o[0], reverse=True)
    total, pris = 0, []
    for p, v in ordre:
        if p <= P:
            pris.append((p, v))
            P -= p
            total += v
    return total, pris


def sac_fractionnaire(objets, P):
    ordre = sorted(objets, key=lambda o: o[1] / o[0], reverse=True)
    total = 0
    for p, v in ordre:
        if P == 0:
            break
        x = min(1, P / p)
        total += x * v
        P -= x * p
    return total


def sac_exhaustif(objets, P, i=0):
    if i == len(objets):
        return 0
    p, v = objets[i]
    meilleur = sac_exhaustif(objets, P, i + 1)
    if p <= P:
        meilleur = max(meilleur, v + sac_exhaustif(objets, P - p, i + 1))
    return meilleur


objets = [(6, 30), (3, 14), (4, 16), (2, 9)]
assert sac_binaire_glouton(objets, 10)[0] == 44
assert sac_exhaustif(objets, 10) == 46
assert sac_fractionnaire(objets, 10) == 48.5
assert sac_binaire_glouton([(12, 40), (2, 12), (5, 25), (8, 32)], 15)[0] == 69

random.seed(1)
echecs = 0
for _ in range(200):
    essai = [(random.randint(1, 15), random.randint(1, 30)) for _ in range(8)]
    g = sac_binaire_glouton(essai, 30)[0]
    o = sac_exhaustif(essai, 30)
    assert g <= o <= sac_fractionnaire(essai, 30) + 1e-9
    echecs += g < o
assert echecs > 0
print("échecs du glouton sur 200 tirages :", echecs)


# 3. Activités
def activites(L):
    choisies, fin = [], float("-inf")
    for d, f in sorted(L, key=lambda a: a[1]):
        if d >= fin:
            choisies.append((d, f))
            fin = f
    return choisies


demandes = [(1, 4), (3, 5), (0, 6), (5, 7), (3, 9), (5, 9), (6, 10), (8, 11), (8, 12),
            (2, 14), (12, 16)]
assert activites(demandes) == [(1, 4), (5, 7), (8, 11), (12, 16)]


# 4. Huffman
def frequences(texte):
    d = {}
    for c in texte:
        d[c] = d.get(c, 0) + 1
    return d


def insere(F, t):
    i = 0
    while i < len(F) and F[i][1] <= t[1]:
        i += 1
    F.insert(i, t)


def arbre_huffman(freq):
    F = []
    for c, n in freq.items():
        insere(F, ([c, [], []], n))
    while len(F) >= 2:
        a1, p1 = F.pop(0)
        a2, p2 = F.pop(0)
        insere(F, ([p1 + p2, a1, a2], p1 + p2))
    return F[0][0]


def codes(arbre, prefixe, d):
    etiq, g, dr = arbre
    if g == [] and dr == []:
        d[etiq] = prefixe
    else:
        codes(g, prefixe + "0", d)
        codes(dr, prefixe + "1", d)
    return d


def compresse(texte, d):
    return "".join(d[c] for c in texte)


def decompresse(bits, d):
    inverse = {code: c for c, code in d.items()}
    mot, res = "", []
    for b in bits:
        mot += b
        if mot in inverse:
            res.append(inverse[mot])
            mot = ""
    return "".join(res)


texte = "abracadabra"
assert frequences(texte) == {"a": 5, "b": 2, "r": 2, "c": 1, "d": 1}
d = codes(arbre_huffman(frequences(texte)), "", {})
assert d == {"a": "0", "c": "100", "d": "101", "b": "110", "r": "111"}
bits = compresse(texte, d)
assert len(bits) == 23
assert decompresse(bits, d) == texte
assert all(not y.startswith(x) for x in d.values() for y in d.values() if x != y)

exemple_cours = {"a": 45, "b": 13, "c": 12, "d": 16, "e": 9, "f": 5}
dc = codes(arbre_huffman(exemple_cours), "", {})
assert dc == {"a": "0", "b": "101", "c": "100", "d": "111", "e": "1101", "f": "1100"}
assert sum(exemple_cours[c] * len(dc[c]) for c in dc) == 224

phrase = "les algorithmes gloutons ne reviennent jamais en arriere"
dp = codes(arbre_huffman(frequences(phrase)), "", {})
print("bits Huffman :", len(compresse(phrase, dp)), "; sur 8 bits :", 8 * len(phrase))
assert decompresse(compresse(phrase, dp), dp) == phrase


# 5. Chemin glouton dans une matrice
def glouton(M, j):
    n, m = len(M), len(M[0])
    C = [j]
    for i in range(1, n):
        meilleur = j
        for k in [j - 1, j + 1]:
            if 0 <= k < m and M[i][k] < M[i][meilleur]:
                meilleur = k
        j = meilleur
        C.append(j)
    return C


def cout_exhaustif(M, i, j):
    if i == len(M) - 1:
        return M[i][j]
    return M[i][j] + min(cout_exhaustif(M, i + 1, k)
                         for k in (j - 1, j, j + 1) if 0 <= k < len(M[0]))


contre = [[0, 9, 9], [1, 2, 9], [100, 100, 0]]
C = glouton(contre, 0)
assert C == [0, 0, 0]
assert sum(contre[i][C[i]] for i in range(3)) == 101
assert cout_exhaustif(contre, 0, 0) == 2

trouve = False
for _ in range(100):
    M = [[random.randint(0, 99) for _ in range(4)] for _ in range(4)]
    C = glouton(M, 0)
    cg = sum(M[i][C[i]] for i in range(4))
    assert cg >= cout_exhaustif(M, 0, 0)
    trouve = trouve or cg > cout_exhaustif(M, 0, 0)
assert trouve

print("TP 4 : tous les tests passent")
