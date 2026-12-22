"""TP 3 (MPSI) : récursivité. Corrigé complet, vérifié par des assert."""


# ---------- Partie 1 : échauffement ----------

def fact(n):
    assert type(n) == int and n >= 0, "n doit être un entier naturel"
    return 1 if n == 0 else n * fact(n - 1)


assert fact(0) == 1 and fact(6) == 720


def somme_chiffres(n):
    return n if n < 10 else somme_chiffres(n // 10) + n % 10


def binaire(n):
    return str(n) if n < 2 else binaire(n // 2) + str(n % 2)


def pgcd(a, b):
    return a if b == 0 else pgcd(b, a % b)


assert somme_chiffres(2026) == 10
assert binaire(13) == "1101" and binaire(0) == "0"
assert pgcd(70, 112) == 14

appels = 0


def puissance(x, n):
    global appels
    appels += 1
    if n == 0:
        return 1
    y = puissance(x, n // 2)
    return y * y if n % 2 == 0 else x * y * y


assert puissance(3, 1000) == 3**1000
assert appels == 11          # n = 1000, 500, 250, ..., 1, 0


# ---------- Partie 2 : listes et chaînes ----------

def somme(L, i=0):
    return 0 if i == len(L) else L[i] + somme(L, i + 1)


def appartient(x, L, i=0):
    if i == len(L):
        return False
    return L[i] == x or appartient(x, L, i + 1)


def palindrome(s):
    return len(s) <= 1 or (s[0] == s[-1] and palindrome(s[1:-1]))


assert somme([3, 5, 7]) == 15
assert appartient(5, [3, 5, 7]) and not appartient(4, [3, 5, 7])
assert palindrome("kayak") and palindrome("") and not palindrome("maroc")


def recherche(L, x, g, d):
    if g > d:
        return -1
    m = (g + d) // 2
    if L[m] == x:
        return m
    if L[m] < x:
        return recherche(L, x, m + 1, d)
    return recherche(L, x, g, m - 1)


T = [2, 5, 8, 13, 21, 34, 55]
assert all(recherche(T, v, 0, len(T) - 1) == i for i, v in enumerate(T))
assert recherche(T, 4, 0, len(T) - 1) == -1


def aplatir(L):
    res = []
    for e in L:
        if type(e) == list:
            res += aplatir(e)
        else:
            res.append(e)
    return res


assert aplatir([1, [2, [3, 4], []], [[5]]]) == [1, 2, 3, 4, 5]


# ---------- Partie 3 : récursivité double et mutuelle ----------

def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)


def fib_rapide(n):
    if n == 0:
        return 0, 1
    a, b = fib_rapide(n - 1)
    return b, a + b


assert [fib(n) for n in range(10)] == [fib_rapide(n)[0] for n in range(10)]
assert fib_rapide(50)[0] == 12586269025


def hanoi(n, depart, arrivee, autre):
    if n == 0:
        return []
    return (hanoi(n - 1, depart, autre, arrivee) + [(depart, arrivee)]
            + hanoi(n - 1, autre, arrivee, depart))


def verifier(n, coups):
    piquets = {"A": list(range(n, 0, -1)), "B": [], "C": []}
    for d, a in coups:
        disque = piquets[d].pop()
        assert not piquets[a] or piquets[a][-1] > disque
        piquets[a].append(disque)
    return piquets["C"] == list(range(n, 0, -1))


for n in range(1, 9):
    coups = hanoi(n, "A", "C", "B")
    assert len(coups) == 2**n - 1 and verifier(n, coups)


def sierpinski(n):
    if n == 0:
        return ["*"]
    T = sierpinski(n - 1)
    marge = " " * 2**(n - 1)
    haut = [marge + ligne + marge for ligne in T]
    bas = [ligne + " " + ligne for ligne in T]
    return haut + bas


S = sierpinski(3)
assert len(S) == 8 and S[0].strip() == "*" and S[-1].count("*") == 8


def femme(n):
    return 1 if n == 0 else n - homme(femme(n - 1))


def homme(n):
    return 0 if n == 0 else n - femme(homme(n - 1))


assert [femme(n) for n in range(10)] == [1, 1, 2, 2, 3, 3, 4, 5, 5, 6]
assert [homme(n) for n in range(10)] == [0, 0, 1, 2, 2, 3, 4, 4, 5, 6]


# ---------- Concours : CNC 2015 et CNC 2016 ----------

def estEntier(x):
    s = str(x)
    if len(s) <= 1:
        return s != "" and s in "0123456789"
    return estEntier(s[0]) and estEntier(s[1:])


assert estEntier("12") and estEntier(12) and not estEntier("1a4") and not estEntier("")


def vigenereEncodeRec(CH, CL, i=0):
    if i == len(CH):
        return ""
    rang = (ord(CH[i]) - ord("A") + ord(CL[i % len(CL)]) - ord("A")) % 26
    return chr(ord("A") + rang) + vigenereEncodeRec(CH, CL, i + 1)


assert vigenereEncodeRec("HEYHEYCETETE", "ABC") == "HFAHFACFVEUG"

print("\n".join(S))
print("TP 3 : tous les tests passent.")
