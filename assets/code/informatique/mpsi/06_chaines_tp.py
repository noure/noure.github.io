"""TP 6 (MPSI) : chaînes de caractères. Corrigé autonome, vérifié par des assert."""
from random import choice, randint, seed

# ---------- 1. Manipulations ----------

def compte_voyelles(s):
    n = 0
    for c in s.lower():
        if c in "aeiouy":
            n += 1
    return n


def initiales(nom):
    return "".join([mot[0].upper() + "." for mot in nom.split()])


def nettoie(s):
    return "".join([c for c in s.lower() if c.isalpha()])


def est_palindrome(s):
    for i in range(len(s) // 2):
        if s[i] != s[len(s) - 1 - i]:
            return False
    return True


assert compte_voyelles("Analyse") == 4 and compte_voyelles("") == 0
assert initiales("ecole mohammadia d'ingenieurs") == "E.M.D."
assert est_palindrome(nettoie("Esope reste ici et se repose."))
assert not est_palindrome("maroc") and est_palindrome("")

# ---------- 2. Recherche de motif ----------

def positions(m, t):
    return [i for i in range(len(t) - len(m) + 1) if t[i:i + len(m)] == m]


def comparaisons(m, t):
    c = 0
    for i in range(len(t) - len(m) + 1):
        for j in range(len(m)):
            c += 1
            if t[i + j] != m[j]:
                break
    return c


assert positions("aa", "aaaa") == [0, 1, 2] and "aaaa".count("aa") == 2
assert positions("xyz", "ab") == []
assert comparaisons("aaab", "a" * 20) == (20 - 4 + 1) * 4

# ---------- 3. Cryptographie ----------

A = ord("A")


def decale(c, k):
    if not ("A" <= c <= "Z"):
        return c
    return chr((ord(c) - A + k) % 26 + A)


def cesar(texte, k):
    return "".join([decale(c, k) for c in texte])


def vigenere(texte, cle, sens=1):
    return "".join([decale(c, sens * (ord(cle[i % len(cle)]) - A))
                    for i, c in enumerate(texte)])


def cle_probable(code):
    effectifs = [0] * 26
    for c in code:
        if "A" <= c <= "Z":
            effectifs[ord(c) - A] += 1
    plus = 0
    for x in range(26):
        if effectifs[x] > effectifs[plus]:
            plus = x
    return (plus - (ord("E") - A)) % 26


assert cesar("ZEBRE", 3) == "CHEUH"
assert cesar(cesar("MAROC", 11), -11) == "MAROC"
assert vigenere("CESTUNBELETE", "ABC") == "CFUTVPBFNEUG"
assert vigenere(vigenere("MAROC", "CLE"), "CLE", -1) == "MAROC"
assert cle_probable(cesar("LES ELEVES ECRIVENT LE PROGRAMME", 7)) == 7

# ---------- 4. Compression ----------

def rle(s):
    res, i = [], 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        res.append((s[i], j - i))
        i = j
    return res


def decode_rle(L):
    return "".join([c * n for c, n in L])


def rle_texte(s):
    return "".join([str(n) + c for c, n in rle(s)])


def decode_texte(code):
    res, n = [], 0
    for c in code:
        if c.isdigit():
            n = 10 * n + int(c)
        else:
            res.append(c * n)
            n = 0
    return "".join(res)


seed(2)
for _ in range(200):
    s = "".join([choice("aab") for _ in range(randint(0, 40))])
    assert decode_rle(rle(s)) == s and decode_texte(rle_texte(s)) == s
assert rle_texte("aaaabbbcaa") == "4a3b1c2a"
assert rle_texte("z" * 12) == "12z"

print("TP 6 : tous les tests sont passés.")
