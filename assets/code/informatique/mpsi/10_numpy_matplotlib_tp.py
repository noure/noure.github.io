"""TP 10 (MPSI) : numpy et matplotlib. Corrigé complet, autonome, vérifié par des assert."""
import matplotlib.pyplot as plt
import numpy as np


# ---------- Partie 1 : tableaux ----------
def bords(n, p):
    M = np.zeros((n, p), dtype=int)
    M[0, :] = M[-1, :] = 1
    M[:, 0] = M[:, -1] = 1
    return M


def table_multiplication(n):
    v = np.arange(1, n + 1)
    return v.reshape(n, 1) * v


def normaliser(x):
    return (x - x.min()) / (x.max() - x.min())


assert bords(3, 4).tolist() == [[1, 1, 1, 1], [1, 0, 0, 1], [1, 1, 1, 1]]
assert table_multiplication(3).tolist() == [[1, 2, 3], [2, 4, 6], [3, 6, 9]]
assert np.allclose(normaliser(np.array([2.0, 4.0, 6.0])), [0, 0.5, 1])


# ---------- Partie 2 : matrices ----------
def trace(A):
    return sum(A[i, i] for i in range(A.shape[0]))


def transposee(A):
    n, p = A.shape
    B = np.zeros((p, n), dtype=A.dtype)
    for i in range(n):
        for j in range(p):
            B[j, i] = A[i, j]
    return B


def puissance(A, k):
    R = np.eye(A.shape[0], dtype=A.dtype)
    while k > 0:
        if k % 2 == 1:
            R = R @ A
        A = A @ A
        k //= 2
    return R


F = np.array([[1, 1], [1, 0]])
assert trace(F) == 1
assert np.array_equal(transposee(np.arange(6).reshape(2, 3)), np.arange(6).reshape(2, 3).T)
assert puissance(F, 10).tolist() == [[89, 55], [55, 34]]
assert np.array_equal(puissance(F, 0), np.eye(2, dtype=int))

A = np.array([[4.0, -1, 0], [-1, 4, -1], [0, -1, 4]])
b = np.array([3.0, 2, 3])
x = np.linalg.solve(A, b)
assert np.allclose(x, [1, 1, 1])


# ---------- Partie 3 : tracés ----------
def trace_polynome(coeffs, a, b, n=200):
    """coeffs[i] est le coefficient de x**i. Renvoie abscisses et ordonnées."""
    x = np.linspace(a, b, n)
    y = np.zeros(n)
    for c in reversed(coeffs):          # schéma de Horner
        y = y * x + c
    plt.figure()
    plt.plot(x, y, label="P(x)")
    plt.axhline(0, color="k", linewidth=0.5)
    plt.xlabel("x")
    plt.legend()
    plt.grid()
    plt.close()
    return x, y


x, y = trace_polynome([-2, 0, 1], 0, 2, 5)
assert np.allclose(y, x**2 - 2)


def marche_aleatoire(n, graine=1):
    rng = np.random.default_rng(graine)
    pas = rng.choice([-1, 1], size=n)
    return np.concatenate(([0], np.cumsum(pas)))


p = marche_aleatoire(1000)
assert len(p) == 1001 and p[0] == 0
assert np.all(np.abs(np.diff(p)) == 1)
plt.figure()
plt.subplot(1, 2, 1)
plt.plot(p)
plt.subplot(1, 2, 2)
plt.hist(np.diff(p), bins=2)
plt.close()

print("TP 10 : tous les tests passent")
