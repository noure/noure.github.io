"""TP 2 (MPSI) : bases de Python. Corrigé complet, vérifié par des assert."""


# ---------- Partie 1 : affectations et tests ----------

def trier3(a, b, c):
    if a > b:
        a, b = b, a
    if b > c:
        b, c = c, b
    if a > b:
        a, b = b, a
    return a, b, c


for t in [(1, 2, 3), (1, 3, 2), (2, 1, 3), (2, 3, 1), (3, 1, 2), (3, 2, 1)]:
    assert trier3(*t) == (1, 2, 3)


def duree(s):
    return f"{s // 3600} h {s % 3600 // 60} min {s % 60} s"


def bissextile(a):
    return (a % 4 == 0 and a % 100 != 0) or a % 400 == 0


def imc(masse, taille):
    v = masse / taille**2
    if v < 18.5:
        return "maigreur"
    elif v < 25:
        return "normal"
    elif v < 30:
        return "surpoids"
    return "obésité"


assert duree(100000) == "27 h 46 min 40 s"
assert bissextile(2024) and not bissextile(1900) and bissextile(2000)
assert imc(70, 1.75) == "normal" and imc(100, 1.70) == "obésité"


# ---------- Partie 2 : boucles ----------

def fact(n):
    p = 1
    for k in range(2, n + 1):
        p *= k
    return p


def som_fact(n):
    p, s = 1, 1
    for k in range(1, n + 1):
        p *= k
        s += p
    return s


def puissance(x, n):
    r = 1
    for _ in range(n):
        r *= x
    return r


assert fact(0) == 1 and fact(5) == 120
assert som_fact(3) == 10
assert puissance(2, 10) == 1024 and puissance(7, 0) == 1


def premier(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def liste_premiers(N):
    return [n for n in range(N) if premier(n)]


assert liste_premiers(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]


def nombres_parfaits(N):
    res = []
    for n in range(2, N):
        s = 0
        for d in range(1, n // 2 + 1):
            if n % d == 0:
                s += d
        if s == n:
            res.append(n)
    return res


assert nombres_parfaits(500) == [6, 28, 496]


def triangle(n):
    res = ""
    for i in range(1, n + 1):
        res += " " * (n - i) + "*" * (2 * i - 1) + "\n"
    return res


assert triangle(3) == "  *\n ***\n*****\n"


# ---------- Partie 3 : listes et fonctions ----------

def somme(L):
    s = 0
    for e in L:
        s += e
    return s


def moyenne(L):
    assert len(L) > 0, "liste vide"
    return somme(L) / len(L)


def grand(L):
    m = L[0]
    for e in L:
        if e > m:
            m = e
    return m


def petit(L):
    m = L[0]
    for e in L:
        if e < m:
            m = e
    return m


L = [12, 5, 18, 7, 18]
assert somme(L) == 60 and moyenne(L) == 12
assert grand(L) == 18 and petit(L) == 5 and grand([-3, -1, -7]) == -1


def appliquer(f, L):
    return [f(e) for e in L]


def filtrer(critere, L):
    return [e for e in L if critere(e)]


assert appliquer(lambda x: x * x, [1, 2, 3]) == [1, 4, 9]
assert filtrer(lambda x: x % 2 == 0, L) == [12, 18, 18]


def composer(f, n):
    def fn(x):
        for _ in range(n):
            x = f(x)
        return x
    return fn


assert composer(lambda x: 2 * x, 10)(1) == 1024

print("TP 2 : tous les tests passent.")
