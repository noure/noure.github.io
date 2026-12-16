"""TP 12 -- Traitement de données : CSV, numpy, moindres carrés, sqlite3."""
import csv
import sqlite3
import tempfile
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt


# --- Q1. Fabriquer un jeu de données (chute libre bruitée)
def ecrit_mesures(chemin, n=40, g=9.81, bruit=0.02):
    rng = np.random.default_rng(39)
    t = np.linspace(0.05, 1.0, n)
    z = 0.5 * g * t**2 + rng.normal(0, bruit, n)
    with open(chemin, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["t", "z"])
        for a, b in zip(t, z):
            w.writerow([f"{a:.4f}", f"{b:.4f}"])


# --- Q2. Relire
def lit_mesures(chemin):
    with open(chemin, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        lignes = [(float(d["t"]), float(d["z"])) for d in r]
    A = np.array(lignes)
    return A[:, 0], A[:, 1]


# --- Q4. Régression linéaire
def droite(x, y):
    xm, ym = x.mean(), y.mean()
    a = ((x - xm) * (y - ym)).sum() / ((x - xm)**2).sum()
    b = ym - a * xm
    r2 = 1 - ((y - a * x - b)**2).sum() / ((y - ym)**2).sum()
    return a, b, r2


# --- Q6. Moyenne glissante
def glissante(y, k):
    c = np.cumsum(np.concatenate(([0.0], y)))
    return (c[k:] - c[:-k]) / k


# --- Q7. Base de notes
def cree_base():
    con = sqlite3.connect(":memory:")
    con.executescript("""
        CREATE TABLE eleve (id INTEGER PRIMARY KEY, nom TEXT NOT NULL, classe TEXT);
        CREATE TABLE note (eleve INTEGER REFERENCES eleve(id),
                           matiere TEXT, valeur REAL);
    """)
    con.executemany("INSERT INTO eleve VALUES (?, ?, ?)",
                    [(1, "Amine", "MPSI1"), (2, "Lina", "MPSI1"), (3, "Omar", "MPSI2"),
                     (4, "Sara", "MPSI2"), (5, "Yanis", "MPSI2"), (6, "Nour", "MPSI1")])
    con.executemany("INSERT INTO note VALUES (?, ?, ?)",
                    [(1, "maths", 12), (1, "physique", 15), (2, "maths", 17),
                     (2, "physique", 16), (3, "maths", 9), (3, "physique", 11),
                     (4, "maths", 14.5), (4, "physique", 13), (5, "maths", 7)])
    return con


# --- Q7 à Q10. Requêtes
REQUETES = {
    "Q7 élèves de MPSI2":
        "SELECT nom FROM eleve WHERE classe = 'MPSI2' ORDER BY nom",
    "Q8 moyennes par matière":
        """SELECT matiere, COUNT(*), ROUND(AVG(valeur), 2)
           FROM note GROUP BY matiere ORDER BY matiere""",
    "Q9 moyennes >= 12":
        """SELECT nom, ROUND(AVG(valeur), 2) AS moy
           FROM eleve JOIN note ON eleve.id = note.eleve
           GROUP BY eleve.id HAVING moy >= 12 ORDER BY moy DESC""",
    "Q10 élèves sans note":
        """SELECT nom FROM eleve
           WHERE id NOT IN (SELECT eleve FROM note)""",
    "Q10 meilleure note de maths":
        """SELECT nom, valeur FROM eleve JOIN note ON id = eleve
           WHERE matiere = 'maths'
             AND valeur = (SELECT MAX(valeur) FROM note WHERE matiere = 'maths')""",
}


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as d:
        chemin = Path(d) / "chute.csv"
        ecrit_mesures(chemin)
        t, z = lit_mesures(chemin)
    print("Q2", t.shape, t[:3], z[:3])
    print(f"Q3 z : min {z.min():.3f}  max {z.max():.3f}  moyenne {z.mean():.3f}"
          f"  écart type {z.std():.3f}")
    a, b, r2 = droite(t**2, z)
    print(f"Q4 z = {a:.4f} t^2 + ({b:.4f})   R^2 = {r2:.5f}   g ~ {2 * a:.3f}")
    print("   np.polyfit :", np.round(np.polyfit(t**2, z, 1), 4))
    dossier = Path(__file__).resolve().parent / "figures"
    dossier.mkdir(exist_ok=True)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.5, 3.3))
    ax1.plot(t**2, z, "o", ms=3, label="mesures")
    ax1.plot(t**2, a * t**2 + b, label="droite des moindres carrés")
    ax1.set(xlabel="$t^2$ (s$^2$)", ylabel="z (m)")
    ax1.legend(fontsize=8)
    res = z - a * t**2 - b
    ax2.plot(t, res, "o", ms=3)
    ax2.axhline(0, color="gray", lw=0.8)
    ax2.set(xlabel="t (s)", ylabel="résidu (m)")
    fig.tight_layout()
    fig.savefig(dossier / "tp12.pdf")
    print("Q5 figure enregistrée : figures/tp12.pdf")
    print(f"   écart type des résidus : {res.std():.4f}")
    print("Q6", glissante(np.array([1., 2., 6., 4., 5., 9.]), 3))
    con = cree_base()
    for titre, sql in REQUETES.items():
        print(titre)
        for ligne in con.execute(sql):
            print("   ", ligne)
    con.close()
