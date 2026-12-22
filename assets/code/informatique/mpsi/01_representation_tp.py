"""TP 1 (MPSI) : représentation des nombres. Corrigé complet, vérifié par des assert."""

CHIFFRES = "0123456789ABCDEF"


# ---------- Partie 1 : changements de base ----------

def vers_base(N, b):
    if N == 0:
        return "0"
    s = ""
    while N > 0:
        s = CHIFFRES[N % b] + s
        N //= b
    return s


def vers_decimal(s, b):
    v = 0
    for c in s:
        v = v * b + CHIFFRES.index(c)
    return v


for b in range(2, 17):
    for N in range(1000):
        assert vers_decimal(vers_base(N, b), b) == N
assert vers_base(45, 2) == "101101" and vers_base(48879, 16) == "BEEF"


def quatre_bits(v):
    s = vers_base(v, 2)
    return "0" * (4 - len(s)) + s


TABLE = [quatre_bits(v) for v in range(16)]


def hexa_vers_binaire(s):
    res = ""
    for c in s:
        res += TABLE[CHIFFRES.index(c)]
    return res


def binaire_vers_hexa(s):
    s = "0" * (-len(s) % 4) + s          # compléter à gauche
    res = ""
    for i in range(0, len(s), 4):
        res += CHIFFRES[TABLE.index(s[i:i + 4])]
    return res


assert hexa_vers_binaire("B5E") == "101101011110"
assert binaire_vers_hexa("1010101111") == "2AF"


def nombre_de_bits(N):
    return len(vers_base(N, 2))


assert nombre_de_bits(1000) == 10
assert all(nombre_de_bits(N) == N.bit_length() for N in range(1, 2000))


# ---------- Partie 2 : complément à deux ----------

def completer(s, n):
    return "0" * (n - len(s)) + s


def coder(x, n):
    assert -2**(n - 1) <= x < 2**(n - 1), "dépassement de capacité"
    return completer(vers_base(x % 2**n, 2), n)


def decoder(mot):
    c = vers_decimal(mot, 2)
    return c - 2**len(mot) if mot[0] == "1" else c


assert coder(-45, 8) == "11010011"
assert all(decoder(coder(x, 8)) == x for x in range(-128, 128))


def addition(X, Y):
    Z, r = "", 0
    for i in range(len(X) - 1, -1, -1):
        t = int(X[i]) + int(Y[i]) + r
        Z = str(t % 2) + Z
        r = t // 2
    return Z


def oppose(mot):
    inverse = ""
    for c in mot:
        inverse += "1" if c == "0" else "0"
    return addition(inverse, completer("1", len(mot)))


assert all(decoder(oppose(coder(x, 8))) == -x for x in range(-127, 128))


def somme_signee(a, b, n):
    r = decoder(addition(coder(a, n), coder(b, n)))
    return r, r != a + b


assert somme_signee(77, -100, 8) == (-23, False)
assert somme_signee(100, 50, 8) == (-106, True)


# ---------- Partie 3 : flottants ----------

def bits_fraction(x, n):
    s = ""
    for _ in range(n):
        x = 2 * x
        bit = int(x)
        s += str(bit)
        x -= bit
    return s


assert bits_fraction(0.375, 5) == "01100"
assert bits_fraction(0.2, 8) == "00110011"


def valeur_flottant(mot):
    s = int(mot[0])
    E = vers_decimal(mot[1:9], 2)
    f = 0.0
    for i, c in enumerate(mot[9:], start=1):
        f += int(c) * 2.0**(-i)
    return (-1)**s * (1 + f) * 2.0**(E - 127)


assert valeur_flottant("0" + "10000010" + "101101" + "0" * 17) == 13.625
assert valeur_flottant(hexa_vers_binaire("3F400000")) == 0.75
assert valeur_flottant(hexa_vers_binaire("C0D00000")) == -6.5

k = 0
while 1.0 + 2.0**(-k) != 1.0:
    k += 1
assert k == 53


# ---------- Partie 4 : caractères ----------

def en_majuscules(ch):
    res = ""
    for c in ch:
        if "a" <= c <= "z":
            res += chr(ord(c) - ord("a") + ord("A"))
        else:
            res += c
    return res


assert en_majuscules("Mpsi 2026, été!") == "MPSI 2026, éTé!"


def en_binaire(texte):
    res = ""
    for c in texte:
        res += completer(vers_base(ord(c), 2), 8)
    return res


def depuis_binaire(bits):
    res = ""
    for i in range(0, len(bits), 8):
        res += chr(vers_decimal(bits[i:i + 8], 2))
    return res


assert en_binaire("Hi") == "0100100001101001"
assert depuis_binaire(en_binaire("Concours CNC")) == "Concours CNC"

# ---------- TD : opérations du CNC 2023 ----------


def XOR(X, Y):
    return "".join("1" if x != y else "0" for x, y in zip(X, Y))


def rotation_droite(X, p):
    return X[len(X) - p:] + X[:len(X) - p]


A = "01000011010011100100001100100000"
B = "00110010001100000011001000110011"
assert XOR(A, B) == "01110001011111100111000100010011"
assert rotation_droite("01000011010011100100001100100111", 12) == "00110010011101000011010011100100"
assert addition("1" * 29 + "010", "0" * 27 + "11100") == "0" * 27 + "10110"


def bin_fract(x, n):
    r = x ** (1 / n)
    return bits_fraction(r - int(r), 32)


assert bin_fract(2, 2) == "01101010000010011110011001100111"
assert bin_fract(7, 2) == "10100101010011111111010100111010"

print("TP 1 : tous les tests passent.")
