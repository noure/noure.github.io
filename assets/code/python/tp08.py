"""TP 08 -- Probabilités et méthode de Monte-Carlo (graine fixée)."""
import random
from math import comb, pi, sqrt
from pathlib import Path
import matplotlib.pyplot as plt


# --- Q1. Loi empirique de la somme de deux dés
def somme_des(N, rng):
    c = {s: 0 for s in range(2, 13)}
    for _ in range(N):
        c[rng.randint(1, 6) + rng.randint(1, 6)] += 1
    return {s: k / N for s, k in c.items()}


# --- Q2. Anniversaires
def anniv_exact(n):
    p = 1.0
    for k in range(n):
        p *= (365 - k) / 365
    return 1 - p


def anniv_simule(n, N, rng):
    ok = 0
    for _ in range(N):
        if len({rng.randrange(365) for _ in range(n)}) < n:
            ok += 1
    return ok / N


# --- Q3. Aire du quart de disque
def estime_pi(N, rng):
    dedans = 0
    for _ in range(N):
        x, y = rng.random(), rng.random()
        if x * x + y * y <= 1:
            dedans += 1
    return 4 * dedans / N


# --- Q5. Loi géométrique
def temps_premier_succes(p, rng):
    n = 1
    while rng.random() >= p:
        n += 1
    return n


# --- Q6. Collectionneur de vignettes
def collection(m, rng):
    vues, n = set(), 0
    while len(vues) < m:
        vues.add(rng.randrange(m))
        n += 1
    return n


# --- Q7. Marche aléatoire
def marche(n, rng):
    return sum(rng.choice((-1, 1)) for _ in range(n))


# --- Q8. Ruine du joueur
def ruine(a, b, N, rng):
    perdu = 0
    for _ in range(N):
        x = a
        while 0 < x < a + b:
            x += rng.choice((-1, 1))
        perdu += (x == 0)
    return perdu / N


if __name__ == "__main__":
    rng = random.Random(2026)
    f = somme_des(360_000, rng)
    for s in (2, 4, 7, 10, 12):
        th = (6 - abs(s - 7)) / 36
        print(f"Q1 P(S={s:2}) fréquence {f[s]:.4f}   théorie {th:.4f}")
    for n in (10, 23, 50):
        e, s = anniv_exact(n), anniv_simule(n, 100_000, rng)
        print(f"Q2 n={n}  exact {e:.4f}  simulé {s:.4f}")
    for N in (100, 10_000, 1_000_000):
        e = estime_pi(N, rng)
        print(f"Q3 N={N:<8} pi ~ {e:.5f}  erreur {abs(e - pi):.5f}")
    Ns = [100, 400, 1600, 6400, 25600]
    rms = []
    for N in Ns:
        r = sqrt(sum((estime_pi(N, rng) - pi)**2 for _ in range(100)) / 100)
        rms.append(r)
        print(f"Q4 N={N:<6} écart quadratique {r:.4f}   rms*sqrt(N) = {r * sqrt(N):.2f}")
    plt.figure(figsize=(6, 3.6))
    plt.loglog(Ns, rms, "o-", label="écart quadratique observé (100 essais)")
    p = pi / 4
    plt.loglog(Ns, [4 * sqrt(p * (1 - p) / N) for N in Ns], "--", label="théorie")
    plt.xlabel("N")
    plt.ylabel("erreur")
    plt.legend()
    plt.grid(True, which="both", alpha=0.3)
    plt.tight_layout()
    dossier = Path(__file__).resolve().parent / "figures"
    dossier.mkdir(exist_ok=True)
    plt.savefig(dossier / "tp08.pdf")
    print("Q4 figure enregistrée : figures/tp08.pdf")
    T = [temps_premier_succes(0.2, rng) for _ in range(100_000)]
    m = sum(T) / len(T)
    v = sum((t - m)**2 for t in T) / len(T)
    print(f"Q5 moyenne {m:.3f} (théorie 5)   variance {v:.2f} (théorie 20)")
    C = [collection(20, rng) for _ in range(20_000)]
    H = sum(1 / k for k in range(1, 21))
    print(f"Q6 moyenne {sum(C)/len(C):.2f}   théorie 20 H_20 = {20 * H:.2f}")
    M = [marche(100, rng) for _ in range(20_000)]
    print(f"Q7 E(S) ~ {sum(M)/len(M):.3f}   E(S^2) ~ {sum(x*x for x in M)/len(M):.1f}")
    print(f"   P(S=0) ~ {M.count(0)/len(M):.4f}   théorie {comb(100, 50)/2**100:.4f}")
    for a, b in ((5, 5), (3, 7), (8, 2)):
        r = ruine(a, b, 40_000, rng)
        print(f"Q8 a={a} b={b}  ruine simulée {r:.3f}   b/(a+b) = {b/(a+b):.3f}")
