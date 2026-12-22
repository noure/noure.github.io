"""TP 14 (MPSI) : équations différentielles. Corrigé complet, autonome, vérifié par des assert."""
from math import cos, exp, log2, pi, sin, sqrt

import numpy as np
from scipy.integrate import odeint


def euler(f, t0, y0, T, N):
    h = T / N
    t, Y = [t0], [y0]
    for n in range(N):
        Y.append(Y[n] + h * f(t[n], Y[n]))
        t.append(t0 + (n + 1) * h)
    return t, Y


def heun(f, t0, y0, T, N):
    h = T / N
    t, Y = [t0], [y0]
    for n in range(N):
        k1 = f(t[n], Y[n])
        k2 = f(t[n] + h, Y[n] + h * k1)
        Y.append(Y[n] + h * (k1 + k2) / 2)
        t.append(t0 + (n + 1) * h)
    return t, Y


def rk4(f, t0, y0, T, N):
    h = T / N
    t, Y = [t0], [y0]
    for n in range(N):
        k1 = f(t[n], Y[n])
        k2 = f(t[n] + h/2, Y[n] + h/2 * k1)
        k3 = f(t[n] + h/2, Y[n] + h/2 * k2)
        k4 = f(t[n] + h, Y[n] + h * k3)
        Y.append(Y[n] + h/6 * (k1 + 2*k2 + 2*k3 + k4))
        t.append(t0 + (n + 1) * h)
    return t, Y


def erreur(methode, N):
    t, Y = methode(lambda t, y: t + y, 0, 1, 1, N)
    return max(abs(y - (2*exp(s) - s - 1)) for s, y in zip(t, Y))


for methode, p in [(euler, 1), (heun, 2), (rk4, 4)]:
    assert abs(log2(erreur(methode, 100) / erreur(methode, 200)) - p) < 0.05

# charge d'un condensateur : u' = (E - u) / tau
E, tau = 5.0, 1e-3
t, U = rk4(lambda t, u: (E - u) / tau, 0, 0.0, 5 * tau, 100)
assert abs(U[20] - E * (1 - exp(-1))) < 1e-5

# pendule : theta'' = -(g/l) sin(theta), énergie conservée
g, l = 9.81, 1.0


def pendule(t, X):
    return np.array([X[1], -g / l * sin(X[0])])


def energie(X):
    return X[1]**2 / 2 + g / l * (1 - cos(X[0]))


X0 = np.array([pi / 2, 0.0])
t, Y = rk4(pendule, 0, X0, 10, 2000)
assert abs(energie(Y[-1]) - energie(X0)) < 1e-6
t_e, Y_e = euler(pendule, 0, X0, 10, 2000)
assert energie(Y_e[-1]) > 1.1 * energie(X0)

ref = odeint(lambda X, s: pendule(s, X), X0, t, rtol=1e-10, atol=1e-10)
assert np.max(np.abs(np.array(Y) - ref)) < 1e-5

# instabilité d'Euler
assert abs(euler(lambda t, y: -15*y, 0, 1.0, 4, 20)[1][-1]) > 1e5
assert abs(euler(lambda t, y: -15*y, 0, 1.0, 4, 400)[1][-1]) < 1e-20


# proie-prédateur
def lv(t, X):
    x, y = X
    return np.array([x * (1.0 - 0.5*y), y * (0.2*x - 0.8)])


def invariant(X):
    x, y = X
    return 0.2*x - 0.8*np.log(x) + 0.5*y - 1.0*np.log(y)


t, Y = rk4(lv, 0, np.array([5.0, 2.0]), 30, 3000)
assert max(abs(invariant(v) - invariant(Y[0])) for v in Y) < 1e-6

print("TP 14 : tous les tests passent")
