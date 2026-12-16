"""TP 02 -- Suites : récurrences, Syracuse, Fibonacci, accélération."""
from math import cos, sqrt, log


# --- Q1. Termes d'une suite récurrente
def termes(f, u0, n):
    L = [u0]
    for _ in range(n):
        L.append(f(L[-1]))
    return L


# --- Q2. Héron
def heron(a, eps=1e-12):
    x, n = max(a, 1.0), 0
    while abs(x * x - a) > eps * a:
        x, n = (x + a / x) / 2, n + 1
    return x, n


# --- Q3. Point fixe
def point_fixe(f, x0, eps=1e-10, nmax=10_000):
    x = x0
    for n in range(1, nmax + 1):
        y = f(x)
        if abs(y - x) < eps:
            return y, n
        x = y
    raise RuntimeError("pas de convergence observée")


# --- Q4. Syracuse
def vol(n):
    """(temps de vol, altitude maximale) de n."""
    t, haut = 0, n
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        t += 1
        haut = max(haut, n)
    return t, haut


def record(N):
    cache = {1: 0}
    best, arg = 0, 1
    for k in range(2, N):
        m, pile = k, []
        while m not in cache:
            pile.append(m)
            m = m // 2 if m % 2 == 0 else 3 * m + 1
        t = cache[m]
        for x in reversed(pile):
            t += 1
            cache[x] = t
        if cache[k] > best:
            best, arg = cache[k], k
    return arg, best


# --- Q5. Fibonacci en O(log n) produits matriciels
def mul(A, B):
    (a, b, c, d), (e, f, g, h) = A, B
    return (a*e + b*g, a*f + b*h, c*e + d*g, c*f + d*h)


def fibonacci(n):
    R, M = (1, 0, 0, 1), (1, 1, 1, 0)
    while n > 0:
        if n % 2:
            R = mul(R, M)
        M = mul(M, M)
        n //= 2
    return R[1]


# --- Q6. Série harmonique et constante d'Euler
def gamma_naif(n):
    return sum(1 / k for k in range(1, n + 1)) - log(n)


def gamma_corrige(n):
    return gamma_naif(n) - 1 / (2 * n)


# --- Q7. Delta-2 d'Aitken
def aitken(u):
    v = []
    for a, b, c in zip(u, u[1:], u[2:]):
        den = c - 2 * b + a
        v.append(c if den == 0 else a - (b - a) ** 2 / den)
    return v


# --- Q8. Suite logistique
def attracteur(r, x0=0.2, transitoire=20_000, garde=64, chiffres=5):
    x = x0
    for _ in range(transitoire):
        x = r * x * (1 - x)
    vus = set()
    for _ in range(garde):
        x = r * x * (1 - x)
        vus.add(round(x, chiffres))
    return sorted(vus)


if __name__ == "__main__":
    print("Q1", [round(x, 6) for x in termes(lambda x: sqrt(2 + x), 0, 6)])
    for a in (2, 10, 1e6):
        x, n = heron(a)
        print(f"Q2 a={a:<9} racine={x:.12f}  itérations={n}")
    x, n = point_fixe(cos, 1.0)
    print(f"Q3 point fixe de cos : {x:.10f} en {n} itérations")
    print("Q4", vol(27), record(1_000_000))
    print("Q5", [fibonacci(k) for k in range(12)])
    F = fibonacci(10_000)
    nb = 1
    while 10**nb <= F:
        nb += 1
    print("   F_10000 a", nb, "chiffres et finit par", F % 10**10)
    g = 0.5772156649015329
    for n in (10, 100, 1000, 10000):
        print(f"Q6 n={n:<6} erreur naïve {gamma_naif(n)-g:.2e}   "
              f"erreur corrigée {gamma_corrige(n)-g:.2e}")
    s, S = 0.0, []
    for k in range(12):
        s += 4 * (-1) ** k / (2 * k + 1)
        S.append(s)
    A1 = aitken(S)
    A2 = aitken(A1)
    A3 = aitken(A2)
    for nom, L in (("Leibniz", S), ("Aitken x1", A1), ("Aitken x2", A2), ("Aitken x3", A3)):
        print(f"Q7 {nom:<10} {L[-1]:.12f}")
    for r in (2.8, 3.2, 3.5, 3.83):
        A = attracteur(r)
        print(f"Q8 r={r:<5} {len(A)} valeur(s) : {A}")
