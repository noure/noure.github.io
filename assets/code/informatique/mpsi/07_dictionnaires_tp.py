"""TP 7 (MPSI) : dictionnaires, tuples, ensembles. Corrigé autonome, vérifié par des assert."""

# ---------- 1. Comptages ----------

def occurrences(s):
    d = {}
    for c in s:
        d[c] = d.get(c, 0) + 1
    return d


def plus_frequent(s):
    assert len(s) > 0
    d = occurrences(s)
    best = s[0]
    for c, n in d.items():
        if n > d[best]:
            best = c
    return best


def inverse(d):
    res = {}
    for cle, v in d.items():
        if v not in res:
            res[v] = []
        res[v].append(cle)
    return res


assert occurrences("") == {} and occurrences("aba") == {"a": 2, "b": 1}
assert plus_frequent("abracadabra") == "a" and plus_frequent("ba") == "b"
assert inverse({"a": 1, "b": 2, "c": 1}) == {1: ["a", "c"], 2: ["b"]}

# ---------- 2. Ensembles ----------

def sans_doublons(L):
    vus, res = set(), []
    for x in L:
        if x not in vus:
            vus.add(x)
            res.append(x)
    return res


def jaccard(a, b):
    A, B = set(a.lower().split()), set(b.lower().split())
    if not A | B:
        return 1.0
    return len(A & B) / len(A | B)


assert sans_doublons([3, 1, 3, 2, 1]) == [3, 1, 2]
assert jaccard("la suite converge", "la serie converge") == 0.5
assert jaccard("", "") == 1.0

# ---------- 3. Carnet de notes ----------

def ajoute(carnet, nom, matiere, note):
    if nom not in carnet:
        carnet[nom] = {}
    carnet[nom][matiere] = note


def moyenne_eleve(carnet, nom):
    notes = carnet[nom].values()
    return sum(notes) / len(notes)


def moyenne_matiere(carnet, matiere):
    notes = [f[matiere] for f in carnet.values() if matiere in f]
    return sum(notes) / len(notes)


def classement(carnet):
    L = [(nom, moyenne_eleve(carnet, nom)) for nom in carnet]
    return sorted(L, key=lambda couple: couple[1], reverse=True)


C = {}
for nom, m, p in [("Amal", 15, 13), ("Badr", 11, 16), ("Chada", 18, 14)]:
    ajoute(C, nom, "math", m)
    ajoute(C, nom, "phys", p)
assert moyenne_eleve(C, "Amal") == 14.0
assert moyenne_matiere(C, "phys") == (13 + 16 + 14) / 3
assert classement(C) == [("Chada", 16.0), ("Amal", 14.0), ("Badr", 13.5)]

# ---------- 4. Mémoire de résultats ----------

def syracuse(n, memo):
    chemin = []
    while n not in memo:
        chemin.append(n)
        n = n // 2 if n % 2 == 0 else 3 * n + 1
    longueur = memo[n]
    for x in reversed(chemin):
        longueur += 1
        memo[x] = longueur
    return longueur


memo = {1: 1}
assert syracuse(6, memo) == 9          # 6, 3, 10, 5, 16, 8, 4, 2, 1
record = max(range(1, 10000), key=lambda n: syracuse(n, memo))
assert record == 6171 and memo[record] == 262

print("TP 7 : tous les tests sont passés.")
