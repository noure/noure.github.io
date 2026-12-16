"""TP 01 -- Arithmétique : Euclide, Bézout, crible, exponentiation rapide, RSA."""


# --- Q1. Algorithme d'Euclide
def pgcd(a, b):
    a, b = abs(a), abs(b)
    while b != 0:          # invariant : pgcd(a, b) constant ; variant : b
        a, b = b, a % b
    return a


# --- Q2. Euclide étendu
def bezout(a, b):
    """Renvoie (d, u, v) avec d = pgcd(a, b) = a*u + b*v, pour a, b >= 0."""
    r0, u0, v0 = a, 1, 0
    r1, u1, v1 = b, 0, 1
    while r1 != 0:         # invariant : ri = a*ui + b*vi pour i = 0, 1
        q = r0 // r1
        r0, r1 = r1, r0 - q * r1
        u0, u1 = u1, u0 - q * u1
        v0, v1 = v1, v0 - q * v1
    return r0, u0, v0


# --- Q3. Inverse modulaire
def inverse_mod(a, n):
    d, u, _ = bezout(a % n, n)
    if d != 1:
        raise ValueError(f"{a} n'est pas inversible modulo {n}")
    return u % n


# --- Q4. Crible d'Ératosthène
def crible(n):
    premier = [True] * (n + 1)
    premier[:2] = [False] * min(2, n + 1)
    p = 2
    while p * p <= n:
        if premier[p]:
            for m in range(p * p, n + 1, p):
                premier[m] = False
        p += 1
    return [k for k in range(n + 1) if premier[k]]


# --- Q5. Décomposition en facteurs premiers
def facteurs(n):
    f, d = {}, 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


# --- Q6. Formule de Legendre
def legendre(n, p):
    s, q = 0, n // p
    while q > 0:
        s += q
        q //= p
    return s


# --- Q7. Exponentiation modulaire rapide
def puissance_mod(a, e, n):
    r, a = 1 % n, a % n
    while e > 0:           # invariant : r * a**e congru à la valeur cherchée
        if e % 2 == 1:
            r = r * a % n
        a = a * a % n
        e //= 2
    return r


# --- Q8. Test de Fermat
def passe_fermat(n, a):
    return puissance_mod(a, n - 1, n) == 1


# --- Q9. RSA jouet
def cles_rsa(p, q, e):
    n, phi = p * q, (p - 1) * (q - 1)
    return n, e, inverse_mod(e, phi)


if __name__ == "__main__":
    print("Q1", pgcd(462, 1071), pgcd(0, 7), pgcd(-12, 18))
    d, u, v = bezout(1071, 462)
    print("Q2", (d, u, v), 1071 * u + 462 * v)
    print("Q3", inverse_mod(17, 3120), 17 * inverse_mod(17, 3120) % 3120)
    try:
        inverse_mod(6, 15)
    except ValueError as err:
        print("   erreur :", err)
    print("Q4", crible(60))
    for N in (10**3, 10**4, 10**5, 10**6):
        print(f"   pi({N}) = {len(crible(N))}")
    print("Q5", facteurs(360), facteurs(2**32 + 1))
    f, k = 1, 0
    for i in range(1, 1001):
        f *= i
    while f % 10 == 0:
        f //= 10
        k += 1
    print("Q6", legendre(1000, 5), k)
    p = 2**127 - 1
    print("Q7", puissance_mod(3, 10**18, p) == pow(3, 10**18, p))
    print("Q8", passe_fermat(97, 2), passe_fermat(91, 2), passe_fermat(341, 2))
    tous = all(passe_fermat(561, a) for a in range(2, 561) if pgcd(a, 561) == 1)
    print("   561 :", facteurs(561), "; passe pour toute base première à 561 :", tous)
    n, e, dd = cles_rsa(61, 53, 17)
    c = puissance_mod(1234, e, n)
    print("Q9", (n, e, dd), "chiffré :", c, "déchiffré :", puissance_mod(c, dd, n))
