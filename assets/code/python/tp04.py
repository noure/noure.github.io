"""TP 04 -- Intégration numérique : rectangles, milieu, trapèzes, Simpson."""
from math import exp, pi, sqrt, log2
from pathlib import Path
import matplotlib.pyplot as plt


# --- Q1. Rectangles à gauche
def rect_gauche(f, a, b, n):
    h = (b - a) / n
    return h * sum(f(a + k * h) for k in range(n))


# --- Q2. Point milieu
def milieu(f, a, b, n):
    h = (b - a) / n
    return h * sum(f(a + (k + 0.5) * h) for k in range(n))


# --- Q3. Trapèzes
def trapezes(f, a, b, n):
    h = (b - a) / n
    return h * ((f(a) + f(b)) / 2 + sum(f(a + k * h) for k in range(1, n)))


# --- Q4. Simpson (n sous-intervalles, une parabole sur chacun)
def simpson(f, a, b, n):
    return (2 * milieu(f, a, b, n) + trapezes(f, a, b, n)) / 3


# --- Q7. Doublement jusqu'à la précision voulue
def integre(f, a, b, eps=1e-10):
    n, I = 1, simpson(f, a, b, 1)
    while True:
        n *= 2
        J = simpson(f, a, b, n)
        if abs(J - I) < 15 * eps:
            return J, n
        I = J


# --- Q8. Romberg
def romberg(f, a, b, p):
    R = [[trapezes(f, a, b, 2**i)] for i in range(p + 1)]
    for j in range(1, p + 1):
        for i in range(j, p + 1):
            R[i].append(R[i][j-1] + (R[i][j-1] - R[i-1][j-1]) / (4**j - 1))
    return R[p][p]


if __name__ == "__main__":
    f, a, b, I = exp, 0, 1, exp(1) - 1
    methodes = [("rectangles", rect_gauche), ("milieu", milieu),
                ("trapèzes", trapezes), ("Simpson", simpson)]
    print(f"{'méthode':<11} {'erreur n=10':>12} {'erreur n=20':>12} {'ordre':>6}")
    for nom, M in methodes:
        e1, e2 = abs(M(f, a, b, 10) - I), abs(M(f, a, b, 20) - I)
        print(f"{nom:<11} {e1:12.3e} {e2:12.3e} {log2(e1 / e2):6.2f}")
    print("Q5 Simpson sur x^3 :", simpson(lambda x: x**3, 0, 2, 1),
          "; sur x^4 :", simpson(lambda x: x**4, 0, 2, 1))
    ns = [2**k for k in range(1, 15)]
    plt.figure(figsize=(6.4, 4))
    for nom, M in methodes:
        plt.loglog(ns, [abs(M(f, a, b, n) - I) + 1e-17 for n in ns], "o-", label=nom)
    plt.xlabel("nombre de sous-intervalles n")
    plt.ylabel("erreur absolue")
    plt.legend()
    plt.grid(True, which="both", alpha=0.3)
    plt.tight_layout()
    dossier = Path(__file__).resolve().parent / "figures"
    dossier.mkdir(exist_ok=True)
    plt.savefig(dossier / "tp04.pdf")
    print("Q6 figure enregistrée : figures/tp04.pdf")
    J, n = integre(lambda x: exp(-x * x), 0, 6)
    print(f"Q7 Gauss : {J:.12f} (n = {n}) ; sqrt(pi)/2 = {sqrt(pi)/2:.12f}")
    for p in range(1, 6):
        print(f"Q8 Romberg p={p} : erreur {abs(romberg(f, a, b, p) - I):.1e}")
    g = lambda x: sqrt(x)
    e1 = abs(trapezes(g, 0, 1, 1000) - 2/3)
    e2 = abs(trapezes(g, 0, 1, 2000) - 2/3)
    print(f"Q9 racine sur [0,1], trapèzes : ordre observé {log2(e1/e2):.2f}")
