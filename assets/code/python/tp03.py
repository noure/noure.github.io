"""TP 03 -- Équations numériques : dichotomie, Newton, sécante."""
from math import sin, sqrt


# --- Q1. Dichotomie
def dichotomie(f, a, b, eps=1e-12):
    """Zéro de f continue sur [a, b], f(a)*f(b) <= 0. Renvoie (x, nb_étapes)."""
    fa = f(a)
    if fa * f(b) > 0:
        raise ValueError("f(a) et f(b) sont de même signe")
    n = 0
    while b - a > 2 * eps:     # invariant : f s'annule sur [a, b]
        m = (a + b) / 2
        fm = f(m)
        if fa * fm <= 0:
            b = m
        else:
            a, fa = m, fm
        n += 1
    return (a + b) / 2, n


# --- Q3. Newton
def newton(f, df, x0, eps=1e-12, nmax=100):
    x, hist = x0, [x0]
    for _ in range(nmax):
        d = df(x)
        if d == 0:
            raise ZeroDivisionError(f"dérivée nulle en {x}")
        x_new = x - f(x) / d
        hist.append(x_new)
        if abs(x_new - x) <= eps * max(1, abs(x_new)):
            return x_new, hist
        x = x_new
    raise RuntimeError(f"pas de convergence en {nmax} itérations")


# --- Q6. Sécante
def secante(f, x0, x1, eps=1e-12, nmax=100):
    f0, f1 = f(x0), f(x1)
    for n in range(1, nmax + 1):
        if f1 == f0:
            return x1, n
        x0, x1 = x1, x1 - f1 * (x1 - x0) / (f1 - f0)
        f0, f1 = f1, f(x1)
        if abs(x1 - x0) <= eps * max(1, abs(x1)):
            return x1, n
    raise RuntimeError("pas de convergence")


# --- Q7. Racines simples sur un segment
def racines(f, a, b, N=1000):
    h = (b - a) / N
    res = []
    for i in range(N):
        x, y = a + i * h, a + (i + 1) * h
        if f(x) == 0:
            res.append(x)
        elif f(x) * f(y) < 0:
            res.append(dichotomie(f, x, y)[0])
    return res


# --- Q8. Newton complexe pour z^3 = 1
def bassin(z, nmax=60):
    cibles = [1, complex(-0.5, sqrt(3) / 2), complex(-0.5, -sqrt(3) / 2)]
    for _ in range(nmax):
        if z == 0:
            return None
        z = z - (z**3 - 1) / (3 * z**2)
        for k, c in enumerate(cibles):
            if abs(z - c) < 1e-8:
                return k
    return None


if __name__ == "__main__":
    f = lambda x: x * x - 2
    df = lambda x: 2 * x
    x, n = dichotomie(f, 1, 2)
    print(f"Q1 x = {x:.15f}  en {n} étapes")
    for p in (3, 6, 9, 12):
        print(f"Q2 eps = 1e-{p:<2} : {dichotomie(f, 1, 2, 10.0**-p)[1]} étapes")
    x, h = newton(f, df, 2.0)
    for k, t in enumerate(h):
        print(f"Q3 x_{k} = {t:.16f}   erreur {abs(t - sqrt(2)):.1e}")
    x, h = newton(lambda x: (x - 1)**2, lambda x: 2 * (x - 1), 2.0)
    print(f"Q4 racine double : {len(h) - 1} itérations, x = {x:.13f}")
    g, dg = (lambda x: x**3 - 2*x + 2), (lambda x: 3*x**2 - 2)
    try:
        newton(g, dg, 0.0)
    except RuntimeError as err:
        print("Q5 départ 0  :", err)
    x, h = newton(g, dg, -2.0)
    print(f"   départ -2 : x = {x:.12f} en {len(h) - 1} itérations")
    x, n = secante(f, 1.0, 2.0)
    print(f"Q6 sécante : x = {x:.15f} en {n} itérations")
    R = racines(lambda x: sin(x) - x / 10, -10.01, 10)
    print("Q7", len(R), "racines :", [round(r, 4) + 0.0 for r in R])
    compte = {0: 0, 1: 0, 2: 0, None: 0}
    N = 200
    for i in range(N):
        for j in range(N):
            z = complex(-2 + 4 * (i + 0.5) / N, -2 + 4 * (j + 0.5) / N)
            compte[bassin(z)] += 1
    for k, c in compte.items():
        print(f"Q8 bassin {str(k):4} : {100 * c / N**2:6.2f} %")
