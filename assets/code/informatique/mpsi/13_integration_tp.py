"""TP 13 (MPSI) : intégration numérique. Corrigé complet, autonome, vérifié par des assert."""
from math import cos, e, erf, exp, log2, pi, sin, sqrt

import numpy as np
from scipy.integrate import quad


def rectangles_gauche(f, a, b, n):
    h = (b - a) / n
    return h * sum(f(a + k*h) for k in range(n))


def point_milieu(f, a, b, n):
    h = (b - a) / n
    return h * sum(f(a + (k + 0.5)*h) for k in range(n))


def trapezes(f, a, b, n):
    h = (b - a) / n
    return h * ((f(a) + f(b)) / 2 + sum(f(a + k*h) for k in range(1, n)))


def simpson(f, a, b, n):
    if n % 2:
        raise ValueError("n doit être pair")
    h = (b - a) / n
    s = f(a) + f(b) + sum((4 if k % 2 else 2) * f(a + k*h) for k in range(1, n))
    return h * s / 3


def ordre(methode, f, a, b, exacte, n):
    """Ordre observé : log2 du rapport des erreurs pour n et 2n."""
    e1 = abs(methode(f, a, b, n) - exacte)
    e2 = abs(methode(f, a, b, 2*n) - exacte)
    return log2(e1 / e2)


I = e - 1
for methode, p in [(rectangles_gauche, 1), (point_milieu, 2), (trapezes, 2), (simpson, 4)]:
    assert abs(ordre(methode, exp, 0, 1, I, 32) - p) < 0.05

# exactitude sur les polynômes
assert abs(trapezes(lambda x: 3*x + 1, 0, 2, 1) - 8) < 1e-12
assert abs(simpson(lambda x: x**3, 0, 2, 2) - 4) < 1e-12
assert abs(simpson(lambda x: x**4, 0, 2, 2) - 6.4) > 0.1

# borne théorique des trapèzes
assert abs(trapezes(exp, 0, 1, 476) - I) <= 1e-6

gauss = lambda x: exp(-x*x)
exacte = sqrt(pi) / 2 * erf(1)
assert abs(quad(gauss, 0, 1)[0] - exacte) < 1e-12
assert abs(simpson(gauss, 0, 1, 100) - exacte) < 1e-9

# travail d'une force F(x) = 100 x (1 - x) sur [0, 1] : 50/3 J
assert abs(simpson(lambda x: 100*x*(1 - x), 0, 1, 2) - 50/3) < 1e-12

# données mesurées à pas irrégulier
t = np.array([0.0, 2, 4, 7, 10])
v = np.array([0.0, 6, 10, 12, 12])
d = float(np.sum(np.diff(t) * (v[:-1] + v[1:]) / 2))
assert d == 91.0 == np.trapezoid(v, t)

# valeur efficace d'un signal sinusoïdal d'amplitude 325 V
T = 0.02
u = lambda s: 325 * sin(2*pi*s/T)
eff = sqrt(trapezes(lambda s: u(s)**2, 0, T, 100) / T)
assert abs(eff - 325 / sqrt(2)) < 1e-9

print("TP 13 : tous les tests passent")
