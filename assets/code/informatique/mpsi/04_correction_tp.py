"""TP 4 (MPSI) : correction et terminaison. Corrigé complet, vérifié par des assert."""
from math import gcd


# ---------- Partie 1 : préconditions et tests ----------

def moyenne(L):
    """Précondition : L liste non vide de nombres. Renvoie la moyenne."""
    assert type(L) == list and len(L) > 0, "liste non vide attendue"
    for x in L:
        assert type(x) in (int, float), "nombres attendus"
    s = 0
    for x in L:
        s += x
    return s / len(L)


def refuse(f, *args):
    try:
        f(*args)
    except AssertionError:
        return True
    return False


assert moyenne([10, 14]) == 12
assert refuse(moyenne, []) and refuse(moyenne, "ab") and refuse(moyenne, [1, "2"])


def tester(f, cas):
    echecs = []
    for args, attendu in cas:
        if f(*args) != attendu:
            echecs.append((args, attendu))
    return echecs


def nb_occurrences_faux(x, L):
    c = 0
    for i in range(1, len(L)):
        if L[i] == x:
            c = 1
    return c


def nb_occurrences(x, L):
    c = 0
    for i in range(len(L)):
        if L[i] == x:
            c += 1
        assert c == L[:i + 1].count(x)          # invariant
    return c


CAS = [((3, []), 0), ((3, [3]), 1), ((3, [1, 3, 3]), 2), ((3, [1, 2]), 0)]
assert tester(nb_occurrences_faux, CAS) == [((3, [3]), 1), ((3, [1, 3, 3]), 2)]
assert tester(nb_occurrences, CAS) == []


# ---------- Partie 2 : invariants ----------

def division(a, b):
    assert a >= 0 and b > 0
    q, r = 0, a
    while r >= b:
        v = r
        q, r = q + 1, r - b
        assert a == b * q + r and r >= 0        # invariant
        assert 0 <= r < v                       # variant
    return q, r


assert all(division(a, b) == divmod(a, b) for a in range(60) for b in range(1, 12))


def puiss(x, n):
    assert type(n) == int and n >= 0
    x0, n0 = x, n
    p = 1
    while n != 0:
        if n % 2 == 1:
            p *= x
        x *= x
        n //= 2
        assert p * x**n == x0**n0
    return p


assert all(puiss(3, n) == 3**n for n in range(40))


def pgcd(a, b):
    assert a >= 0 and b >= 0
    d = gcd(a, b)
    while b != 0:
        v = b
        a, b = b, a % b
        assert gcd(a, b) == d and 0 <= b < v
    return a


assert pgcd(70, 112) == 14 and pgcd(5, 0) == 5


def entier(B):
    n = len(B)
    v = 0
    for i in range(n - 1, -1, -1):
        v = 2 * v + int(B[i])
        assert v == sum(int(B[k]) * 2**(k - i) for k in range(i, n))
    return v


assert entier("11101") == 23 and entier("") == 0


def maximum(L):
    assert len(L) > 0
    m = L[0]
    for i in range(1, len(L)):
        if L[i] > m:
            m = L[i]
        assert m == max(L[:i + 1])
    return m


def indice_min(L):
    assert len(L) > 0
    j = 0
    for i in range(1, len(L)):
        if L[i] < L[j]:
            j = i
        assert L[j] == min(L[:i + 1])
    return j


assert maximum([-5, -2, -8]) == -2
assert indice_min([4, 1, 7, 1]) == 1


# ---------- Partie 3 : variants ----------

def syracuse(n, limite):
    assert n >= 1 and limite >= 0
    etapes = 0
    while n != 1 and etapes < limite:           # variant : limite - etapes
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        etapes += 1
    return etapes if n == 1 else None


assert syracuse(7, 1000) == 16 and syracuse(7, 5) is None


def racine(n):
    assert n >= 0
    g, d = 0, n + 1                             # g*g <= n < d*d
    while d - g > 1:
        v = d - g
        m = (g + d) // 2
        if m * m <= n:
            g = m
        else:
            d = m
        assert g * g <= n < d * d
        assert 0 < d - g < v
    return g


assert all(racine(n)**2 <= n < (racine(n) + 1)**2 for n in range(2000))


# ---------- DL et TD ----------

def m91(n):
    return n - 10 if n > 100 else m91(m91(n + 11))


assert all(m91(n) == 91 for n in range(0, 101))

print("TP 4 : tous les tests passent.")
