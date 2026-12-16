"""TP 05 -- Équations différentielles : Euler, Heun, systèmes."""
from math import exp, log2, pi
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt


# --- Q1. Euler explicite (y réel ou tableau numpy)
def euler(F, y0, a, b, n):
    h = (b - a) / n
    t = np.linspace(a, b, n + 1)
    Y = [np.asarray(y0, dtype=float)]
    for k in range(n):
        Y.append(Y[-1] + h * F(t[k], Y[-1]))
    return t, np.array(Y)


# --- Q4. Heun
def heun(F, y0, a, b, n):
    h = (b - a) / n
    t = np.linspace(a, b, n + 1)
    Y = [np.asarray(y0, dtype=float)]
    for k in range(n):
        y = Y[-1]
        k1 = F(t[k], y)
        k2 = F(t[k + 1], y + h * k1)
        Y.append(y + h * (k1 + k2) / 2)
    return t, np.array(Y)


# --- Q6. Oscillateur harmonique : x'' = -x
def oscillateur(t, Y):
    x, v = Y
    return np.array([v, -x])


# --- Q7. Euler symplectique
def euler_symplectique(x0, v0, a, b, n):
    h = (b - a) / n
    Y = [(x0, v0)]
    for _ in range(n):
        x, v = Y[-1]
        v = v - h * x
        Y.append((x + h * v, v))
    return np.array(Y)


# --- Q8. Pendule
def pendule(t, Y):
    th, w = Y
    return np.array([w, -np.sin(th)])


def periode(theta0, h=1e-3):
    """Quatre fois le temps mis pour aller de theta0 (vitesse nulle) à 0."""
    y, t = np.array([theta0, 0.0]), 0.0
    while True:
        k1 = pendule(t, y)
        k2 = pendule(t + h, y + h * k1)
        z = y + h * (k1 + k2) / 2
        if z[0] <= 0:
            return 4 * (t + h * y[0] / (y[0] - z[0]))
        y, t = z, t + h


if __name__ == "__main__":
    F = lambda t, y: y
    for n in (10, 100, 1000):
        _, Y = euler(F, 1.0, 0, 1, n)
        print(f"Q2 n={n:<5} y(1) ~ {Y[-1]:.8f}   (1+1/n)^n = {(1 + 1/n)**n:.8f}")
    for nom, M in (("Euler", euler), ("Heun", heun)):
        e1 = abs(M(F, 1.0, 0, 1, 200)[1][-1] - exp(1))
        e2 = abs(M(F, 1.0, 0, 1, 400)[1][-1] - exp(1))
        print(f"Q3-4 {nom:<6} erreurs {e1:.2e} {e2:.2e}   ordre {log2(e1/e2):.2f}")
    raide = lambda t, y: -50 * y
    for n in (20, 25, 30, 100):
        _, Y = euler(raide, 1.0, 0, 1, n)
        print(f"Q5 n={n:<4} h={1/n:.3f}  y_n = {Y[-1]: .3e}")
    T, n = 20 * pi, 2000
    E = lambda Y: (Y[:, 0]**2 + Y[:, 1]**2) / 2
    _, Ye = euler(oscillateur, [1.0, 0.0], 0, T, n)
    _, Yh = heun(oscillateur, [1.0, 0.0], 0, T, n)
    Ys = euler_symplectique(1.0, 0.0, 0, T, n)
    for nom, Y in (("Euler", Ye), ("Heun", Yh), ("symplectique", Ys)):
        e = E(Y)
        print(f"Q6-7 {nom:<12} énergie min {e.min():.4f}  max {e.max():.4f}")
    plt.figure(figsize=(5, 5))
    for nom, Y in (("Euler", Ye), ("Heun", Yh), ("Euler symplectique", Ys)):
        plt.plot(Y[:, 0], Y[:, 1], label=nom, lw=0.9)
    plt.axis("equal")
    plt.xlabel("x")
    plt.ylabel("x'")
    plt.legend(loc="upper right", fontsize=8)
    plt.tight_layout()
    dossier = Path(__file__).resolve().parent / "figures"
    dossier.mkdir(exist_ok=True)
    plt.savefig(dossier / "tp05.pdf")
    print("Q7 figure enregistrée : figures/tp05.pdf")
    for th0 in (0.1, 1.0, pi / 2, 3.0):
        print(f"Q8 theta0 = {th0:.3f}   T / 2pi = {periode(th0) / (2 * pi):.4f}")
