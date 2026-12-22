"""TP 2 (MP) : tri rapide et tri fusion. Corrigé."""
import random


def identite(x):
    return x


# --- tri fusion
def fusion(A, B, cle, compteur):
    R = []
    i, j = 0, 0
    while i < len(A) and j < len(B):
        compteur[0] += 1
        if cle(A[i]) <= cle(B[j]):
            R.append(A[i])
            i = i + 1
        else:
            R.append(B[j])
            j = j + 1
    return R + A[i:] + B[j:]


def tri_fusion(L, cle=identite, compteur=None):
    if compteur is None:
        compteur = [0]
    if len(L) <= 1:
        return L[:]
    m = len(L) // 2
    return fusion(tri_fusion(L[:m], cle, compteur),
                  tri_fusion(L[m:], cle, compteur), cle, compteur)


# --- tri rapide
def dernier(L, g, d):
    return d


def milieu(L, g, d):
    return (g + d) // 2


def hasard(L, g, d):
    return random.randint(g, d)


def mediane3(L, g, d):
    m = (g + d) // 2
    t = [(L[g], g), (L[m], m), (L[d], d)]
    if t[0] > t[1]:
        t[0], t[1] = t[1], t[0]
    if t[1] > t[2]:
        t[1], t[2] = t[2], t[1]
    if t[0] > t[1]:
        t[0], t[1] = t[1], t[0]
    return t[1][1]


def partition(L, g, d, compteur, cle=identite):
    p = cle(L[d])
    i = g
    for j in range(g, d):
        compteur[0] += 1
        if cle(L[j]) < p:
            L[i], L[j] = L[j], L[i]
            i = i + 1
    L[i], L[d] = L[d], L[i]
    return i


def tri_rapide(L, choix=hasard, compteur=None, cle=identite):
    if compteur is None:
        compteur = [0]

    def rec(g, d):
        while g < d:
            r = choix(L, g, d)
            L[r], L[d] = L[d], L[r]
            k = partition(L, g, d, compteur, cle)
            if k - g < d - k:       # recursion sur le petit cote
                rec(g, k - 1)
                g = k + 1
            else:
                rec(k + 1, d)
                d = k - 1

    rec(0, len(L) - 1)


# --- applications
def tri_insertion(L, compteur):
    for i in range(1, len(L)):
        x = L[i]
        j = i - 1
        while j >= 0:
            compteur[0] += 1
            if L[j] <= x:
                break
            L[j + 1] = L[j]
            j = j - 1
        L[j + 1] = x


def anagrammes(a, b):
    return len(a) == len(b) and tri_fusion(list(a)) == tri_fusion(list(b))


def ecart_minimal(L):
    T = tri_fusion(L)
    m = T[1] - T[0]
    for i in range(1, len(T) - 1):
        m = min(m, T[i + 1] - T[i])
    return m


if __name__ == "__main__":
    random.seed(3)
    for essai in range(300):
        L = [random.randint(-10, 10) for i in range(random.randint(0, 30))]
        copie = L[:]
        assert tri_fusion(L) == sorted(L) and L == copie
        for choix in [dernier, milieu, hasard, mediane3]:
            M = L[:]
            tri_rapide(M, choix)
            assert M == sorted(L)

    eleves = [("Amal", 14), ("Badr", 11), ("Chadi", 14)]
    note = lambda e: e[1]
    assert tri_fusion(eleves, note) == [("Badr", 11), ("Amal", 14), ("Chadi", 14)]

    M = [(2, "a"), (2, "b")]
    tri_rapide(M, dernier, cle=lambda t: t[0])
    assert M == [(2, "b"), (2, "a")]      # non stable
    print("instabilité :", M)

    triee = list(range(1024))
    melangee = triee[:]
    random.seed(2)
    random.shuffle(melangee)
    for nom, L in [("triée", triee), ("mélangée", melangee)]:
        c = [0]
        tri_fusion(L, compteur=c)
        ligne = [("fusion", c[0])]
        for choix in [dernier, milieu, hasard, mediane3]:
            M = L[:]
            c = [0]
            tri_rapide(M, choix, c)
            assert M == triee
            ligne.append((choix.__name__, c[0]))
        print(nom, ligne)
        if nom == "triée":
            assert ligne[0][1] == 5120 and ligne[1][1] == 1024 * 1023 // 2

    presque = list(range(2000))
    for k in range(0, 2000, 100):
        presque[k], presque[k + 1] = presque[k + 1], presque[k]
    mel = presque[:]
    random.shuffle(mel)
    for nom, L in [("presque triée", presque), ("mélangée", mel)]:
        ci, cf = [0], [0]
        M = L[:]
        tri_insertion(M, ci)
        assert M == tri_fusion(L, compteur=cf)
        print(nom, ": insertion", ci[0], "; fusion", cf[0])

    assert anagrammes("chien", "niche") and not anagrammes("chien", "chat")
    assert ecart_minimal([10, 3, 25, 8]) == 2
    print("tous les tests passent")
