"""TP 11 (MPSI) : traitement d'images. Corrigé complet, autonome, vérifié par des assert.

L'image de travail est fabriquée par le programme : aucun fichier externe n'est nécessaire.
"""
import io

import numpy as np
from PIL import Image


def mire(h=64, w=64):
    """Fond sombre, carré clair et disque gris, en RVB."""
    I = np.full((h, w, 3), 30, dtype=np.uint8)
    I[8:28, 8:28] = (250, 220, 40)
    for i in range(h):
        for j in range(w):
            if (i - 44) ** 2 + (j - 40) ** 2 <= 144:
                I[i, j] = (40, 90, 200)
    return I


def gris(I):
    Y = 0.299 * I[:, :, 0] + 0.587 * I[:, :, 1] + 0.114 * I[:, :, 2]
    return np.round(Y).astype(np.uint8)


def negatif(I):
    return 255 - I


def seuil(I, s):
    return np.where(I > s, 255, 0).astype(np.uint8)


def histogramme(G):
    H = [0] * 256
    for ligne in G:
        for v in ligne:
            H[v] += 1
    return H


def miroir(G):
    return G[:, ::-1].copy()


def rotation90(G):
    h, w = G.shape
    J = np.zeros((w, h), dtype=G.dtype)
    for i in range(w):
        for j in range(h):
            J[i, j] = G[j, w - 1 - i]
    return J


def reduire(G, k):
    h, w = G.shape[0] // k, G.shape[1] // k
    J = np.zeros((h, w), dtype=np.uint8)
    for i in range(h):
        for j in range(w):
            J[i, j] = round(float(G[k*i:k*i+k, k*j:k*j+k].mean()))
    return J


def convolution(G, K):
    h, w = G.shape
    r = K.shape[0] // 2
    J = G.astype(float)
    for i in range(r, h - r):
        for j in range(r, w - r):
            J[i, j] = np.sum(K * G[i-r:i+r+1, j-r:j+r+1].astype(float))
    return J


def contours(G, s):
    Sx = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]])
    N = np.hypot(convolution(G, Sx), convolution(G, Sx.T))
    N[0, :] = N[-1, :] = 0
    N[:, 0] = N[:, -1] = 0
    return seuil(N, s)


def boite_englobante(B):
    """Indices (imin, imax, jmin, jmax) des pixels blancs d'une image binaire."""
    lignes, colonnes = np.nonzero(B == 255)
    return int(lignes.min()), int(lignes.max()), int(colonnes.min()), int(colonnes.max())


I = mire()
tampon = io.BytesIO()
Image.fromarray(I).save(tampon, format="png")
assert np.array_equal(np.array(Image.open(tampon)), I)

G = gris(I)
assert G.shape == (64, 64) and G.dtype == np.uint8
assert G[0, 0] == 30 and G[10, 10] == 208 and G[44, 40] == 88
assert np.array_equal(negatif(negatif(G)), G)

H = histogramme(G)
assert sum(H) == 64 * 64 and H[208] == 400
assert H[88] == int(np.sum(G == 88))

assert np.array_equal(miroir(miroir(G)), G)
assert np.array_equal(rotation90(G), np.rot90(G))
R = G
for _ in range(4):
    R = rotation90(R)
assert np.array_equal(R, G)
assert reduire(G, 2).shape == (32, 32) and reduire(G, 2)[0, 0] == 30

moyenne = np.ones((3, 3)) / 9
uniforme = np.full((5, 5), 77, dtype=np.uint8)
assert np.allclose(convolution(uniforme, moyenne), 77)

C = contours(G, 100)
assert C[18, 18] == 0 and C[8, 18] == 255
assert boite_englobante(seuil(G, 150)) == (8, 27, 8, 27)

print("TP 11 : tous les tests passent")
