"""TP 12 (MPSI) : équations f(x) = 0. Corrigé complet, autonome, vérifié par des assert."""
from math import atan, ceil, cos, log2, sin

from scipy.optimize import bisect, newton


def balayage(f, a, b, n):
    h = (b - a) / n
    return [(a + k*h, a + (k+1)*h) for k in range(n) if f(a + k*h) * f(a + (k+1)*h) < 0]


def dichotomie(f, a, b, eps):
    """Renvoie (racine approchée, nombre de tours)."""
    fa = f(a)
    if fa * f(b) > 0:
        raise ValueError("pas de changement de signe")
    n = 0
    while b - a > 2 * eps:
        m = (a + b) / 2
        fm = f(m)
        if fa * fm <= 0:
            b = m
        else:
            a, fa = m, fm
        n += 1
    return (a + b) / 2, n


def newton_raphson(f, df, x0, eps, nmax=50):
    x = x0
    for n in range(1, nmax + 1):
        d = df(x)
        if d == 0:
            raise ValueError("tangente horizontale")
        pas = f(x) / d
        x -= pas
        if abs(pas) <= eps:
            return x, n
    raise ValueError("pas de convergence")


def secante(f, x0, x1, eps, nmax=100):
    f0, f1 = f(x0), f(x1)
    for n in range(1, nmax + 1):
        x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
        if abs(x2 - x1) <= eps:
            return x2, n
        x0, f0, x1, f1 = x1, f1, x2, f(x2)
    raise ValueError("pas de convergence")


f = lambda x: cos(x) - x
df = lambda x: -sin(x) - 1
REF = 0.7390851332151607

assert len(balayage(lambda x: x**3 - 3*x + 1, -3, 3, 12)) == 3

r, n = dichotomie(f, 0, 1, 1e-10)
assert abs(r - REF) <= 1e-10 and n == ceil(log2(1 / 2e-10)) == 33

s, k = newton_raphson(f, df, 0.5, 1e-10)
assert abs(s - REF) < 1e-12 and k <= 6

t, j = secante(f, 0, 1, 1e-10)
assert abs(t - REF) < 1e-12 and k <= j < n

assert abs(bisect(f, 0, 1, xtol=1e-12) - REF) < 1e-11
assert abs(newton(f, 0.5, fprime=df) - REF) < 1e-10

for fonction, derivee, x0 in [
        (lambda x: x**3 - 2*x + 2, lambda x: 3*x**2 - 2, 0.0),    # cycle
        (atan, lambda x: 1 / (1 + x*x), 1.5),                     # divergence
        (lambda x: x*x - 2, lambda x: 2*x, 0.0)]:                 # dérivée nulle
    try:
        newton_raphson(fonction, derivee, x0, 1e-10, nmax=6)
        raise AssertionError("un échec était attendu")
    except ValueError:
        pass

print("TP 12 : tous les tests passent ;", n, k, j)
